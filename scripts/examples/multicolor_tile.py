"""Export a parametric two-material inlay tile and verify the actual files.

uv run --with manifold3d --with trimesh --with numpy --with scipy --with networkx --with lxml scripts/examples/multicolor_tile.py --out out/tile
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import numpy as np
import trimesh
from manifold3d import Manifold


def mesh(solid):
    data = solid.to_mesh()
    return trimesh.Trimesh(data.vert_properties[:, :3], data.tri_verts, process=True)


def solid(part):
    from manifold3d import Mesh

    if not part.is_volume:
        raise ValueError('Export is not a closed, positive-volume mesh')
    result = Manifold(Mesh(np.ascontiguousarray(part.vertices, dtype=np.float32),
                           np.ascontiguousarray(part.faces, dtype=np.uint32)))
    if result.is_empty():
        raise ValueError('Manifold could not reconstruct the exported mesh')
    return result


def verify(parts, parent):
    solids = [solid(p) for p in parts]
    base, accent = solids
    eps = max(1e-5, parent.volume() * 1e-6)
    if (base ^ accent).volume() > eps:
        raise ValueError('Materials overlap')
    union = base + accent
    if (parent - union).volume() + (union - parent).volume() > eps:
        raise ValueError('Material union differs from the source')
    return union.volume()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, default=36, help='tile width in mm')
    parser.add_argument('--inlay-width', type=int, default=16, help='inlay width in mm')
    parser.add_argument('--out', type=Path, default=Path('out/tile'))
    args = parser.parse_args()
    if not 8 <= args.width <= 200 or not 2 <= args.inlay_width <= args.width - 4:
        parser.error('use width 8–200 mm and leave at least 2 mm on each side of the inlay')

    parent = Manifold.cube([args.width, 24, 4])
    tool = Manifold.cube([args.inlay_width, 12, 2]).translate([(args.width - args.inlay_width) / 2, 6, 3])
    parts = {'base': mesh(parent - tool), 'accent': mesh(parent ^ tool)}
    args.out.mkdir(parents=True, exist_ok=True)
    scene = trimesh.Scene()
    scene.graph.update(frame_to='Inlay tile', frame_from=scene.graph.base_frame, matrix=np.eye(4))
    for name, part in parts.items():
        part.export(args.out / f'{name}.stl')
        scene.add_geometry(part, geom_name=name, node_name=name, parent_node_name='Inlay tile')
    packaged = args.out / 'tile.3mf'
    scene.export(packaged)

    stls = [trimesh.load_mesh(args.out / f'{name}.stl') for name in parts]
    reopened = trimesh.load_scene(packaged, process=False)
    instances = {}
    for node in reopened.graph.nodes_geometry:
        transform, name = reopened.graph[node]
        part = reopened.geometry[name].copy()
        part.apply_transform(transform)
        instances[name] = part
    if set(instances) != set(parts) or len(reopened.graph.nodes_geometry) != len(parts):
        raise ValueError(f'Unexpected 3MF material parts: {list(instances)}')
    with ZipFile(packaged) as archive:
        root = ET.fromstring(archive.read('3D/3dmodel.model'))
    if len(root.findall('./{*}build/{*}item')) != 1 or root.get('unit') != 'millimeter':
        raise ValueError('Expected one build item in millimeters')
    for name, stl in zip(parts, stls):
        first, second = solid(stl), solid(instances[name])
        if (first - second).volume() + (second - first).volume() > 1e-4:
            raise ValueError(f'{name} does not match across exports')
    volume = verify(stls, parent)
    verify([instances[name] for name in parts], parent)
    print(f'PASS: {args.width} × 24 × 4 mm; {volume:.1f} mm³; aligned base/accent STLs and one multipart 3MF')


if __name__ == '__main__':
    main()
