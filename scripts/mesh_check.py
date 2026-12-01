"""Check that an STL is a printable solid before anyone looks at it.

    uv run --with trimesh --with numpy --with networkx --with scipy scripts/mesh_check.py part.stl [--bodies 1]

Prints JSON and exits 1 if the mesh is not a closed, positive-volume solid
with the expected body count. Passing this does NOT prove the part fits —
it proves the file is worth rendering and test-printing.
"""
import argparse
import json
import sys

import trimesh

p = argparse.ArgumentParser()
p.add_argument("stl", nargs="+")
p.add_argument("--bodies", type=int, default=1, help="expected connected bodies")
a = p.parse_args()

ok_all = True
report = []
for path in a.stl:
    m = trimesh.load_mesh(path)
    bodies = int(m.body_count)
    r = {
        "file": path,
        "extents_mm_assumed": [round(float(v), 2) for v in m.extents],
        "triangles": int(len(m.faces)),
        "watertight": bool(m.is_watertight),
        "is_volume": bool(m.is_volume),
        "volume_mm3": round(float(m.volume), 1),
        "bodies": bodies,
    }
    r["pass"] = r["watertight"] and r["is_volume"] and r["volume_mm3"] > 0 and bodies == a.bodies
    ok_all &= r["pass"]
    report.append(r)

print(json.dumps(report, indent=2))
sys.exit(0 if ok_all else 1)
