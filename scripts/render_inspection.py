"""Render a labelled multi-angle inspection sheet of an exported STL with headless Blender.

    blender -b -P scripts/render_inspection.py -- part.stl out_dir [--color 2a9d8f] [--title "My part"]

Writes plan/front/side/underside/three-quarter/detail PNGs plus
inspection-sheet.png (2x3 grid). Always render the exact file you are about
to ship - never a separate preview model.
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if len(argv) < 2:
    sys.exit("usage: blender -b -P render_inspection.py -- part.stl out_dir [--color hex] [--title text]")
stl, out = Path(argv[0]), Path(argv[1])
color = argv[argv.index("--color") + 1] if "--color" in argv else "2a9d8f"
title = argv[argv.index("--title") + 1] if "--title" in argv else stl.stem
out.mkdir(parents=True, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items} else "CYCLES"
if scene.render.engine == "CYCLES":
    scene.cycles.samples = 32
scene.render.resolution_x = scene.render.resolution_y = 800
scene.render.film_transparent = False
scene.view_settings.view_transform = "Standard"
world = bpy.data.worlds.new("w"); scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.80, 0.82, 0.85, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = 0.35

bpy.ops.wm.stl_import(filepath=str(stl))
obj = bpy.context.selected_objects[0]
# Centre on origin, sit on the floor.
bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
obj.location = (0, 0, 0)
bpy.ops.object.shade_flat()
bpy.context.view_layer.update()
dims = obj.dimensions
span = max(dims) * 1.35

rgb = tuple(int(color[i:i + 2], 16) / 255 for i in (0, 2, 4))
mat = bpy.data.materials.new("part"); mat.use_nodes = True
bsdf = mat.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (*rgb, 1)
bsdf.inputs["Roughness"].default_value = 0.45
obj.data.materials.append(mat)

def look(o, target=(0, 0, 0)):
    o.rotation_euler = (Vector(target) - o.location).to_track_quat("-Z", "Y").to_euler()

r = span * 2
for loc, energy in [((r, -r, r * 1.4), 4.0), ((-r, -r * 0.5, r * 0.6), 1.0), ((0, r, r * 0.3), 0.8)]:
    bpy.ops.object.light_add(type="SUN", location=loc); l = bpy.context.object
    l.data.energy = energy; look(l)

bpy.ops.object.camera_add(); cam = bpy.context.object; scene.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = r * 10

views = [
    ("plan", (0, 0, r), span),
    ("front", (0, -r, 0.0001), span),
    ("side", (r, 0, 0.0001), span),
    ("underside", (0, 0.0001, -r), span),
    ("three-quarter", (r * 0.8, -r, r * 0.7), span * 1.1),
    ("detail", (-r * 0.6, -r * 0.8, r * 0.5), span * 0.95),
]
paths = []
for name, loc, scale in views:
    cam.location = loc; look(cam); cam.data.ortho_scale = scale
    p = out / f"{name}.png"; scene.render.filepath = str(p)
    bpy.ops.render.render(write_still=True); paths.append((name, p))

# Assemble a 3x2 sheet using Blender's own image API (no Pillow needed).
W = H = 800; cols, rows = 3, 2
sheet = bpy.data.images.new("sheet", W * cols, H * rows)
px = [0.98] * (W * cols * H * rows * 4)
for i, (name, p) in enumerate(paths):
    img = bpy.data.images.load(str(p)); src = list(img.pixels)
    cx, cy = (i % cols) * W, (rows - 1 - i // cols) * H
    for y in range(H):
        row = src[y * W * 4:(y + 1) * W * 4]
        start = ((cy + y) * W * cols + cx) * 4
        px[start:start + W * 4] = row
sheet.pixels = px
sheet.filepath_raw = str(out / "inspection-sheet.png"); sheet.file_format = "PNG"; sheet.save()
print("inspection sheet:", out / "inspection-sheet.png", "| views:", ", ".join(n for n, _ in paths),
      f"| bounds mm (assumed units): {dims.x:.2f} x {dims.y:.2f} x {dims.z:.2f}")
