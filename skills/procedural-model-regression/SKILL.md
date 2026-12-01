---
name: procedural-model-regression
description: Use when revising 3D models. Verify shape and fit.
version: 0.1.0
author: dvgpro, Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [threejs, geometry, regression, visual-testing]
    related_skills: [systematic-debugging, test-driven-development]
---
# Procedural model regression

## When to use
Use for primitive-built objects with detached parts, incorrect cylinder axes, or wrong grounding. Keep kind identifiers, root transforms, and save schemas stable.

## Photo-derived printable parts
1. Establish scale from a measured part dimension or a known-size reference in the same plane. In the most nearly overhead view, compute `part span in pixels / reference span in pixels × reference width`. Label nominal stationery sizes and resulting dimensions as estimates; they do not establish fit tolerances or hidden depths.
2. Trace both material and empty space. For a mounting feature, inspect the end and underside before choosing a cut: identify the entry face, insertion direction, back wall and retaining lip. A blind pocket can resemble a side-entry slot in plan yet block the mating part entirely.
3. Keep the prior revision; export the changed model in millimeters to a new path. Reload that STL with `trimesh.load_mesh`, check extents, `is_volume` and expected `body_count`, then inspect the clearance along the insertion direction. Watertightness checks the mesh, not the fit; call a photo-only reconstruction a test-fit prototype.
4. Deliver a refreshed, labeled multi-angle inspection sheet **with every revised STL**, not just a close-up. Import the exact export using Blender's `bpy.ops.wm.stl_import`; render the same orthographic plan, side, underside and three-quarter views across revisions. Add an end-on view aligned with the opening and an oblique detail that exposes its depth. Assemble the PNGs on a contrasting background, inspect the sheet, and attach it alongside the STL so the requester can compare the whole part without asking again.

## Three.js procedure
1. Read the primitive helpers before rotating anything. A Y-up cylinder positioned with baseY + height/2 keeps that center when rotated; rotation does not correct position. Prefer endpoint-defined rods or a shared optical assembly group.
2. Write one failing geometric test per defect before fixing that model. Test world axes, cap endpoints, coplanarity, support connections, and floor bounds rather than names alone.
3. Call updateWorldMatrix(true, true) before calculating child bounds: setFromObject(child) alone can leave ancestor scale stale and produce misleading assertions.
4. Use connected bounding-box graphs only as a coarse smoke check; add cap/axle endpoint assertions for critical connections because diagonal boxes can overlap without geometry touching. Transform ray-hit normals with the inverse-transpose normal matrix (then normalize), not transformDirection(matrixWorld), when lenses or other meshes have nonuniform scale. For wearer-facing optics, place eye rays inside the headband and separately inspect external rear views so a preserved strap does not masquerade as missing lenses.
5. Render every changed model from front, side, and isometric views with neutral hemisphere/key/fill lighting. Use the actual production builder, not a separate mock model. For Vite, a Playwright route can serve a throwaway harness whose imports point at /src modules without adding a debug route to production.
6. Save individual PNGs and a contact sheet in a persistent artifact directory. Inspect images, then verify the actual room at desktop and mobile sizes. In an isolated browser context, assign kinds, use the real pickup button, replace objects, and reload to verify saved compatibility.
7. For animated parts (liquid, flames, a fish in a bowl), drive them from the renderer's
   existing per-frame hook rather than a timer: make the transform a pure function of absolute
   time so it never drifts or allocates, bound the path inside its vessel in local space, freeze
   it under reduced-motion, and release it with the group's dispose path. Assert the bounds at
   several sampled times; a browser test proves motion by diffing frames seconds apart against a
   control scene without the object, which must stay pixel-identical.
8. For indicator lights, prefer emissive materials driven by the same per-frame hook; add a real
   THREE light only where the object *is* a light source, and register it in the project's existing
   light budget by the name that budget looks for. Let the budget publish its verdict (a flag on the
   light) and have the per-frame pulse read that flag, so animation can never relight a light the
   budget switched off. Prove it by placing more glowing objects than the cap and re-checking the
   lit count while animating.
9. Run the full suite and production build. If needed, bundle the final regression tests against git HEAD source through an esbuild onLoad plugin to prove the unchanged baseline fails without reverting the working tree.

## Pitfalls
- A browser screenshot is not evidence until visually inspected.
- Give the visual harness its own unused port and confirm the served module contains your change
  before trusting any render: a dev server another worktree left running answers on the expected
  port and silently serves a different tree, so screenshots and browser tests validate code you
  did not write.
- A transparent vessel that writes depth culls whatever moves behind it. When contents disappear
  only from some angles, set `depthWrite: false` on the glass before touching the contents'
  geometry.
- Objects that depict something real (a globe, a map, a flag) must be checked against the real
  thing, not for plausibility: build them from actual outline data and ray-probe known interior
  and exterior coordinates. Arbitrary blobs pass every geometric test and still read as wrong.
- Do not modify personal browser saves or expose new preview ports for a visual harness.
- For z-fighting, compare same-facing world-space triangle planes and positive-area projected overlaps; reject buried overlaps with an outward visibility probe. Bounding-box intersection alone flags valid joints. Document exact-coplanar/centroid-sampling limits rather than claiming every temporal artifact is eliminated.
- Inspect partial torus defaults before rotating: a Three.js half torus starts as an upward XY arch. Assert endpoints enter their supports as well as checking silhouette height.
- On stepped landings, check both tread height and footprint: equal-height boxes must meet at their edges, not overlap. Inspect raised transparent XR guides separately before changing them.
- System Chromium may require --use-angle=gl --enable-webgl --ignore-gpu-blocklist when bundled Playwright Chromium cannot create WebGL; preserve isolated contexts and report lack of physical-headset testing.
- Camera-axis labels differ from semantic forward direction for vehicles; explicitly use the project's coordinate convention.
- Selected objects may intentionally float in the room; inspect unselected state and local floor bounds to distinguish geometry bugs from selection animation.
- Disambiguate furniture “buttons” before changing XR controls: inspect upholstery tufts as well as action pills. Parent tufts to the tilted backrest and assert their centers/radii straddle its local front plane; fixed world-Z rows detach as the back slopes.
- For seeded-room kind refreshes, first join content, representation and placement IDs; disambiguate by title and URL, not by visual nickname. Preserve a pre-change fixture outside the production rooms glob and deep-compare the whole expected room so unrelated content cannot drift. Test fresh browser contexts separately from existing-save priority; verify Notes/URL through the real content editor when the inspector does not display notes.
- Extend the shared kind catalog rather than creating alternate assignment paths. Verify labels, thumbnails, desktop picker, XR list, save reload, pickup/place, and unchanged content identity for every added kind.

- Test media surfaces with populated content, not only bare builders: duplicate title and preview planes can z-fight while bare-model coplanar tests pass. In the palace catalog, `recordSleeve` is the vinyl jacket; `record` and `turntable` are players, not jacket surfaces.

## Imported-asset suitability gate
- Before integrating a user mesh, inspect archive member names/sizes without extracting originals, count actual triangles, measure gzip bytes, and inspect reference images. A low-poly-looking reference can hide a dense reconstructed mesh.
- Check whether the export preserves UVs/materials before promising texture reuse. Standard STL has no UV coordinates; separate texture atlases cannot recover the original mapping. A file named `shaded.png` may itself be an atlas, not a rendered preview.
- For conditional lightweight-only requests, reject an oversized/unmapped export without app edits rather than substituting a lookalike. Report measured geometry/texture costs, distinguish estimated GPU memory and draw calls from rendered measurements, and request a decimated UV-preserving GLB. Compare against an isolated build of the intended commit, not a potentially stale shared dist directory.

## Verification
Require failing-baseline/passing-fixed geometry checks, passing suite/build, screenshots for every model/view and desktop/mobile room, no browser runtime errors, and unchanged identifiers/save schema.
