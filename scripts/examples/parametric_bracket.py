"""Parametric L-bracket: the smallest complete example of the scripted workflow.

Edit a number, re-run, get a new verified STL. No mouse required.

    uv run --with manifold3d --with trimesh --with numpy scripts/examples/parametric_bracket.py \
        --width 30 --leg 40 --thickness 4 --hole 3.4 --out bracket.stl

Units are millimetres. The script refuses to write a part that is not one
watertight solid.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold

p = argparse.ArgumentParser()
p.add_argument("--width", type=float, default=30.0, help="bracket width (Y)")
p.add_argument("--leg", type=float, default=40.0, help="length of each leg")
p.add_argument("--thickness", type=float, default=4.0)
p.add_argument("--hole", type=float, default=3.4, help="clearance hole for M3")
p.add_argument("--gusset", type=float, default=12.0, help="0 disables the gusset")
p.add_argument("--out", type=Path, default=Path("bracket.stl"))
a = p.parse_args()

assert a.thickness * 2 < a.leg, "legs too short for thickness"
assert a.hole < a.width - 2 * a.thickness, "hole would break through the edge"

base = Manifold.cube([a.leg, a.width, a.thickness])
wall = Manifold.cube([a.thickness, a.width, a.leg])
part = base + wall

if a.gusset > 0:
    # Triangular gusset centred on the width, extruded through a thin slab.
    g = a.gusset
    pts = np.array([[0, 0], [g, 0], [0, g]], dtype=float)
    gusset = (
        CrossSection([pts.tolist()])
        .extrude(a.thickness)
        .rotate([90, 0, 0])
        .translate([a.thickness, (a.width + a.thickness) / 2, a.thickness])
    )
    part = part + gusset

def hole_z(x, y):
    return Manifold.cylinder(a.thickness * 3, a.hole / 2, a.hole / 2, 48).translate([x, y, -a.thickness])

def hole_x(y, z):
    return Manifold.cylinder(a.thickness * 3, a.hole / 2, a.hole / 2, 48).rotate([0, 90, 0]).translate([-a.thickness, y, z])

for y in (a.width * 0.25, a.width * 0.75):
    part = part - hole_z(a.leg * 0.7, y) - hole_x(y, a.leg * 0.7)

m = part.to_mesh()
mesh = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts, process=True)
assert mesh.is_volume and mesh.body_count == 1, "refusing to export: not one watertight solid"
a.out.parent.mkdir(parents=True, exist_ok=True)
mesh.export(a.out)
print(json.dumps({
    "stl": str(a.out),
    "extents_mm": [round(float(v), 2) for v in mesh.extents],
    "volume_mm3": round(float(mesh.volume), 1),
    "watertight": bool(mesh.is_watertight),
    "bodies": int(mesh.body_count),
}, indent=2))
