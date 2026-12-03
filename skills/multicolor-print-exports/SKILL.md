---
name: multicolor-print-exports
description: Use when splitting a model into printable color parts.
version: 0.1.0
author: Pluto, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
---

# Multicolor print exports

## When to use

Use for logo inlays, lettering, accent stripes, and other designs that should ship as named filament regions. Use slicer painting instead if the request is just to color one mesh in a particular slicer. Preview colors alone are not printable regions.

## Procedure

1. Start from the approved solid at its existing origin and scale. Name each intended material region and map it to the source art. Keep a copy of the unpartitioned reference solid.
2. Intersect each cutter with the source solid, subtract each accepted region from the remaining material, and assign the remainder to the base. Check for gaps and volume overlap. Keep cutters out of the full screw-head and boss envelopes, not just the bores; check glyph height, separation, and minimum features against the intended print process.
3. Export one multipart 3MF assembly in millimeters with named components. Also export one STL per material, all in the same coordinate system. Do not recenter or rotate each part independently. List the intended filament for each name; do not assume the slicer will assign spool slots from the geometry.
4. Reload both formats. Check positive watertight volumes, named part counts, shared alignment, and agreement between corresponding STL and 3MF parts. Check that the material union reconstructs the source and that pairwise intersections have no positive volume beyond numerical tolerance. Measure bounds too; matching bounds or summed volume alone can hide missing and duplicated material.
5. Open the 3MF in the target slicer and assign filaments to parts. For STL fallback, import all files together as one multipart object, not as separately arranged objects. Inspect layers through inlays, bores and seams before printing. Record slicer and physical checks separately; if not performed, say so.

## Pitfalls

- A color boundary near an existing edge can create slivers that collapse on STL reload. Move the seam or extend the cutter through the intended face; re-run checks rather than hiding the bad mesh.
- An accent can have multiple intentionally disconnected islands, such as separate letters. Check expected body counts instead of treating every multi-body export as broken.
- A watertight assembly or visible accent does not guarantee printable detail, correct tool assignments, or enough purge between filaments.

## Verification example

Run the original, generic [two-material inlay tile](../../scripts/examples/multicolor_tile.py) from the repo root:

```sh
uv run --with manifold3d --with trimesh --with numpy --with scipy --with networkx --with lxml scripts/examples/multicolor_tile.py --out out/tile
```

It writes `tile.3mf`, `base.stl`, and `accent.stl`, reloads them, checks their geometry against the source, and verifies a single 3MF build item. The names are material assignments to make in the slicer, not a printer-specific filament profile.
