# The workflow

```
brief ─► agent + skill ─► parametric script ─► verify ─► render ─► fit coupon ─► print
  ▲                                                                              │
  └────────────── lessons become rules in the skill ◄────────────────────────────┘
```

1. **Brief** – photo/spec/sentence, known dims with source, mating part, insertion direction.
2. **Agent + skill** – Hermes, Claude Code or Codex loads the matching `SKILL.md`.
3. **Script** – manifold3d / shapely / trimesh / bpy / KiCad files. Parameters at the top.
4. **Verify** – `scripts/mesh_check.py`: watertight, one body, extents; clearance along insertion axis.
5. **Render** – `scripts/render_inspection.py` on the exact export.
6. **Fit coupon** – print the critical interface first.
7. **Print** – then feed what you learned back into the skill.

## Then vs now

| | Then (Tinkercad / Blender by hand) | Now (agent + skills + scripts) |
|---|---|---|
| Input | Calipers + memory | Photo, datasheet, product page, sentence |
| Geometry | Clicked primitives | Parametric script you can diff and re-run |
| Change a size | Redo the model | Edit one number, regenerate |
| First check | The print | Mesh checks + six-view render in seconds |
| Documentation | None / screenshots | README, measurement guide, inspection sheet |
| Reuse | In someone's head | Skills + prompts anyone can load |
