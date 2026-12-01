# Virtual Preview Pattern

## Requirements

- Single preview/index.html file, no external dependencies
- Works offline, no CDN, no build step
- Canvas 2D render with interactive controls
- Schematic text block (monospace, color-coded)
- Specs grid
- Responsive layout (stacks on mobile)

## Canvas Render Elements

1. Board outline — rounded rect (bin size, 3.75 mm radius)
2. Mounting holes — 4× circles at 7 mm inset
3. Connector (J1) — **left edge vertical (6 pins stacked) OR top edge right-angle (6 pins horizontal)** with labels
4. Mechanical feature — center (tube, screen, touch pads)
5. SMD parts — opposite edge from connector (R1, C1, etc.)
6. Silk labels — module name, pinout, Gridfinity spec
7. LED glow — radial gradient, animated via requestAnimationFrame

## Interactive Controls

- Brightness slider (0-100%) -> updates LED intensity
- Potentiometer slider (0-100%) -> updates visual knob and a topology-derived current ratio; for N identical LED branches sharing a cathode rheostat, ratio = (R/N)/(R/N + Rp). Keep perceptual glow styling separate from electrical claims.
- Pulse button — 2 s sine-wave animation (all LEDs)
- Cycle Demo button — 0-100-0 sweep (all LEDs)
- Chase button — sequential per-LED animation (phase offset per tube)
- All controls update canvas immediately

## Schematic Text Block

Color classes: .net (red/pink), .comp (gold), .pin (green), .comment (muted)

## Specs Grid

| Label | Value |
|-------|-------|
| Board | 41.5x41.5 mm |
| Height | 56 mm (8U) |
| Bus | DeckRail 6-pin |
| Current | ~25.5 mA @ 5 V |
| Tubes | 3 × 6×30 mm |
| Mount | 4× M3 (3.2mm) |
| Pot | 1kΩ (Bourns 3386P) |

## CSS Variables (dark theme)

:root { --bg:#1a1a2e; --panel:#16213e; --accent:#e94560; --gold:#ffd700; --text:#eaeaea; --muted:#8892b0; }

## JavaScript Pattern

No frameworks, no modules. State: brightness, potValue (0-1), animating, pulsePhase, chaseMode, chasePhase. draw() called on resize, input, animation frame. roundedRect helper for board outline. requestAnimationFrame loop for pulse/cycle/chase. Tube positions stored as array for multi-tube render.

Potentiometer visual: rectangular body at bottom center, rotating gold knob indicator (angle = -90° to +90°), 3 gold pins at bottom edge. Derive the current factor from actual shared or per-branch resistance rather than a fixed linear approximation.

## GitHub Pages Deployment

Workflow at `.github/workflows/pages.yml`:

1. **Build job**: Creates `deploy/` with index.html and copies each `modules/*/preview/` to `deploy/<module>/`
2. **Deploy job**: Uses `actions/upload-pages-artifact@v3` + `actions/deploy-pages@v4`
3. **Trigger**: Push to master/main, or manual dispatch

Key points:
- Pages source must be root (`/`) not `/deploy` — artifact upload handles the path
- **Artifact name must NOT be specified** — `deploy-pages@v4` expects default artifact name
- Index page auto-generates module cards from `modules/*/preview/` directories
- New modules appear automatically — just add `modules/<name>/preview/index.html` and push

```yaml
# .github/workflows/pages.yml (excerpt)
- name: Upload artifact
  uses: actions/upload-pages-artifact@v3
  with:
    path: deploy
```

## Testing and blank-canvas diagnosis

1. Extract each inline script and run a JavaScript syntax check (for example, save to a scratch .js file and run `node --check`). Fix parse errors before changing layout: one unmatched brace prevents the entire script from executing, leaving the canvas at its default 300×150 dimensions.
2. Open the local preview in a browser and capture uncaught exceptions and console errors before reload. Check whether draw/resize functions exist; default canvas dimensions alone do not prove a layout-timing bug.
3. If scripts execute, inspect wrapper bounds and canvas backing dimensions. Only then address sizing; constrain the canvas independently of its container and redraw after layout or observed container resize. Do not report an unverified requestAnimationFrame/fallback change as the root-cause fix.
4. Inspect a screenshot and sample canvas pixels for nontransparent content; title text and successful getContext calls do not establish that a board was drawn. Verify all three tubes and labels are visible within the canvas, not clipped by inverted coordinates or scoped outside their loop.
5. Exercise both sliders and every animation; check redraws and runtime errors after interaction. Compare pixel output before/after changing a control.
6. Test desktop and narrow mobile viewports. Use min-width:0 on grid children and overflow scrolling within schematic blocks so preformatted text cannot expand the entire page.
7. After an approved deployment, watch the exact workflow run ID using `gh run watch <run-id> --exit-status --repo <owner/repo>`, then reload the published module URL and repeat the rendering/interaction checks. If stale content is suspected, compare the served revision with the expected change before blaming the client cache.