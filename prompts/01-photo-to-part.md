# Photo → printable part

**Use when:** there's no drawing – just a photo of the part (ideally square-on, with a ruler or one measured length).

```text
Attached is a photo of {{part, e.g. a clock chime selector cam}}.
Known dimension: {{overall length = 63 mm, measured with calipers}}.
It mounts on {{shaft/post – describe}} and the {{feature}} must slide onto it from {{direction}}.

Rebuild it as a parametric Python script (manifold3d + shapely + trimesh):
- digitise the outline from the most nearly overhead view and scale it from the known dimension
- put every dimension at the top as a named parameter
- inspect end and underside views before deciding whether a mounting feature is a slot, pocket or through-hole
Export one watertight STL in mm, reload it and verify body count and extents,
render six views of the exact export, and list every dimension you estimated vs. measured.
Also make a measurement guide (labelled outline) I can check with calipers.
```

**Good answer:** script + STL + inspection sheet + table of estimated dimensions + measurement guide. Calls it a test-fit prototype.

**Usual follow-up:** "Here are my caliper readings: … Update only those parameters and regenerate."
