---
name: parametric-design
description: Use when building repeatable parametric 3D designs.
version: 0.1.0
author: Pluto, Hermes Agent
license: MIT
platforms: [linux, macos, windows]
---

# Parametric 3D design

## When to use

Use when a printable part must be regenerated, resized, or adapted to several measured interfaces: a mount, a fitted enclosure, an existing part revision, or a photo-based reconstruction. Image-generated meshes may be references, but are not the source of truth for dimensions or interfaces.

## Procedure

1. Write down units, orientation and datums. Separate measured dimensions, datasheet values, photo estimates and clearance choices. Ask for measurements that control fit; label inferred dimensions and choose which ones a coupon will check. Preserve source photos and meshes unchanged.
2. Split the inputs into **fixed interfaces** (hole centers, pivot axes, port planes), **adjustable design choices** (wall thickness, clearances, feature widths), and **derived geometry** (offsets, bounds, profiles). Give inputs descriptive names, units and valid ranges. Keep styling independent of hardware datums. For multiple devices, share compatible interfaces and derive distinct features from each device profile.
3. Write a runnable generator and save the parameter set beside the export. Use analytic CAD when exact curves or STEP matter; script solid operations for mesh-first prototypes. Validate inputs before geometry operations. Change one interface by changing its input, not by globally scaling the whole model and shifting everything else.
4. Generate the baseline and at least one meaningful variant. Reload both exports. Measure a feature that **should change** and a datum that **should stay fixed**; identical output with a different config does not prove a working parameter. Check dimensions, topology and the actual mating clearances, not just bounding boxes. Use comparable inspection views on both versions.
5. Deliver the editable generator, config, versioned exports, checks, and the smallest useful fit coupon when hardware is involved. Label fit, slicing and printing as separate gates. For named filament regions, follow [multicolor print exports](../multicolor-print-exports/SKILL.md).

## Pitfalls

- Do not let clearance edits move fastener patterns or weaken unrelated walls. Check actual features against mating hardware or a measured reference.
- A script is not parametric just because it has constants. Exercise alternate values and prove each exposed input controls the intended geometry.
- A valid STL does not prove printer tolerances, retention, or strength. Do not promise fit from a photo or a mesh check.

## Verification examples

Use the repo’s [parametric bracket](../../scripts/examples/parametric_bracket.py) to compare two widths, keeping leg height and thickness fixed. The [clock selector](../../scripts/examples/clock_chime_selector.py) illustrates a different case: uniform scale from a photo reference is appropriate for initial reconstruction, not for revising a single measured interface. Run [`mesh_check.py`](../../scripts/mesh_check.py) on the actual generated exports. See the [README](../../README.md) for runnable commands.
