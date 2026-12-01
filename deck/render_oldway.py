"""Render the 'old way' illustration: hand-placed Tinkercad-style primitives on a workplane.
blender -b -P deck/render_oldway.py -- deck/assets/oldway.png"""
import bpy, sys, math
from mathutils import Vector
out = sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = 48
sc.render.resolution_x, sc.render.resolution_y = 1400, 1000
sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.86, 0.9, 0.95, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
def mat(name, rgb, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = 0.5
    if alpha < 1: b.inputs["Alpha"].default_value = alpha; m.blend_method = "BLEND"
    return m
def add(o, m): o.data.materials.append(m); bpy.ops.object.shade_smooth() if o.type=="MESH" and "cyl" in o.name.lower() else None; return o
# Workplane
bpy.ops.mesh.primitive_plane_add(size=200); plane = bpy.context.object; plane.data.materials.append(mat("plane", (0.2, 0.45, 0.85)))
bpy.ops.mesh.primitive_grid_add(x_subdivisions=41, y_subdivisions=41, size=200, location=(0,0,0.05)); g = bpy.context.object
g.modifiers.new("wf", "WIREFRAME").thickness = 0.25; g.data.materials.append(mat("grid", (0.85, 0.92, 1)))
# Primitives, slightly misaligned like hand placement
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 4)); b = bpy.context.object; b.scale = (60, 30, 8); add(b, mat("red", (0.85, 0.15, 0.12)))
bpy.ops.mesh.primitive_cube_add(size=1, location=(-26, 0, 24)); v = bpy.context.object; v.scale = (8, 30, 40); v.rotation_euler[1] = math.radians(1.5); add(v, mat("orange", (0.95, 0.55, 0.1)))
bpy.ops.mesh.primitive_cylinder_add(radius=5, depth=20, location=(14, 0, 9)); h = bpy.context.object; h.name="cylHole"; add(h, mat("hole", (0.75, 0.75, 0.78), 0.55))
bpy.ops.mesh.primitive_cylinder_add(radius=5, depth=20, location=(30, 2.5, 9)); h2 = bpy.context.object; h2.name="cylHole2"; add(h2, mat("hole2", (0.75, 0.75, 0.78), 0.55))
bpy.ops.mesh.primitive_cone_add(radius1=9, depth=16, location=(-50, 30, 8)); add(bpy.context.object, mat("purple", (0.55, 0.25, 0.75)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=7, location=(50, 35, 7)); s = bpy.context.object; add(s, mat("green", (0.2, 0.7, 0.3))); bpy.ops.object.shade_smooth()
for loc, e in [((80, -100, 150), 4.0), ((-120, -40, 80), 1.2)]:
    bpy.ops.object.light_add(type="SUN", location=loc); l = bpy.context.object; l.data.energy = e
    l.rotation_euler = (Vector((0,0,0)) - l.location).to_track_quat("-Z","Y").to_euler()
bpy.ops.object.camera_add(location=(95, -125, 95)); c = bpy.context.object; sc.camera = c; c.data.lens = 38
c.rotation_euler = (Vector((0, 5, 12)) - c.location).to_track_quat("-Z","Y").to_euler()
sc.render.filepath = out; bpy.ops.render.render(write_still=True); print("wrote", out)
