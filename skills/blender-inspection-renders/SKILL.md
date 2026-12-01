---
name: blender-inspection-renders
description: "Use when showing a 3D part for review. Render the exact STL headless from an agent-written script."
version: 1.0.0
license: MIT
---

# Blender inspection renders

## When to use
After every export a human will review, and when comparing revisions.

## Headless (default – reproducible)
```bash
blender -b -P scripts/render_inspection.py -- part.stl out/ --color 2a9d8f
```
- Import the **exact exported file** with `bpy.ops.wm.stl_import`; never render a separate preview model.
- Orthographic plan, front, side, underside, three-quarter and a detail view. Same cameras every revision so v1/v2 compare like-for-like.
- Use the `Standard` view transform and a mid-grey world; Filmic/AgX on a light background washes parts out.
- `shade_flat()` on imported STLs; smooth shading on triangle soup shows false creases.
- For openings, add an end-on view aligned with the opening and an oblique view that shows its depth.
- For assemblies, render model-only and with-mating-part views; translucent mating parts can hide the geometry you need to check.

## Future: live sessions via Blender MCP (not yet in our workflow)
Use the [blender-mcp](https://github.com/ahujasid/blender-mcp) server + add-on when you want to *talk* to an open scene: check orientation, try materials/lighting for presentation shots, or quickly inspect an imported part. Once a view or material is worth keeping, capture it in a headless script – live-session state is not reproducible.

## Pitfalls
- The add-on executes arbitrary Python in Blender; only connect agents you trust and save your scene first.
- Rendering is not verification. Pair every sheet with `mesh_check.py` output.
