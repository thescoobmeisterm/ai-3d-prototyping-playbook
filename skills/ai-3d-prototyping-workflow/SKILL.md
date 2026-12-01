---
name: ai-3d-prototyping-workflow
description: "Use when turning a description, photo or spec into a printable 3D prototype. Script, verify, render, coupon."
version: 1.0.0
license: MIT
related_skills: [blender-inspection-renders, printable-accessory-design, procedural-model-regression, gridfinity-pcb-modules]
---

# AI-assisted 3D prototyping workflow

## When to use
Any request to make or revise a physical part: brackets, mounts, enclosures for boards, robot parts, clock/mechanism parts, Gridfinity modules. Load the domain skill too (accessories, PCB modules, regression).

## Procedure
1. **Brief first.** Write down: the held/mating object, known dimensions with units and their source (measured, datasheet, estimated from photo), insertion direction, fastening, printer/material. Ask only for dimensions that change the geometry; otherwise proceed and label estimates.
2. **Source files are read-only.** Keep supplied STLs/photos unchanged. Measure them first: bounds, body count, watertightness, key hole spacing.
3. **Geometry is code.** Write a parametric script (manifold3d for CSG, shapely for 2D outlines, trimesh for checks). Put every tunable dimension at the top as a named parameter. Never hand-edit a mesh you cannot regenerate.
4. **Export, then reload and verify the file on disk** – not the in-memory object: one watertight body, positive volume, expected extents. Use `scripts/mesh_check.py`. Check clearance along the insertion direction for anything that receives another part.
5. **Render the exact export** with `scripts/render_inspection.py` (same six views every revision). Inspect end-on and underside views before deciding what a slot or pocket is.
6. **Ship a fit coupon** – the smallest printable piece that tests the critical interface – and say to print it first.
7. **Deliver together:** STL(s), the script, the inspection sheet, a README with assumptions, print orientation and what is unverified.
8. **Feed lessons back.** When a print or review reveals a mistake, add a one-line rule + reason to the relevant skill.

## Pitfalls
- Watertight is not the same as fits. A valid mesh says nothing about tolerance, strength or mechanism behaviour.
- Retailer packaging sizes are not product dimensions; camera bumps dominate published phone thickness.
- Do not infer orientation from a filename or export Z axis.
- Do not globally scale a model to change one interface; it moves pivots, holes and decoration.
- Mark suggested print settings as unsliced until someone has actually sliced them.
