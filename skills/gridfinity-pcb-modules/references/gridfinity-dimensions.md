# Gridfinity Dimensions Reference

## Grid System

- **Grid pitch**: 42 mm × 42 mm (center-to-center of cells)
- **Bin outside dimension**: 42n − 0.5 mm per axis
  - 1×1 = 41.5 mm × 41.5 mm
  - 1×2 = 41.5 mm × 83.5 mm
  - 1×3 = 41.5 mm × 125.5 mm
  - 2×2 = 83.5 mm × 83.5 mm
- **Corner radius**: 3.75 mm (baseplate openings 4 mm)
- **Height unit (1U)**: 7 mm from foot bottom to wall top
- **Stacking lip**: adds ~3.8 mm above wall
- **Bin wall thickness**: ~1.2 mm minimum
- **Foot profile** (bottom-up):
  - 0.35 mm straight
  - 0.7 mm at 45°
  - 1.8 mm straight
  - 2.15 mm at 45°
  - Total: 4.75 mm foot height

## PCB Outline Rules

- PCB outline = bin outside dimension (42n − 0.5 mm)
- Edge.Cuts corner radius = 3.75 mm
- Board thickness: 1.6 mm standard
- Copper clearance from edge: 0.2 mm minimum
- Components must clear bin walls by ≥1 mm

## Height Budget

| Bin Height | Max Component Height |
|------------|---------------------|
| 2U (14 mm) | ~5 mm |
| 4U (28 mm) | ~19 mm |
| 6U (42 mm) | ~33 mm |
| 8U (56 mm) | ~47 mm |

Calculation: bin_height − foot_height (4.75) − PCB_thickness (1.6) − clearance (2)

## Connector Placement

- **Vertical (left edge)**: DeckRail 1×6 2.54 mm header on left edge facing baseplate
  - Pin 1 (GND) = square pad, bottom-most
  - Pin spacing: 2.54 mm
  - Header body sits at board edge, pins extend toward baseplate
- **Right-angle (top edge)**: DeckRail 1×6 2.54 mm header on top edge facing baseplate
  - Pin 1 (GND) = square pad, left-most
  - Pin spacing: 2.54 mm horizontal
  - Header body sits at board edge, pins extend toward baseplate

## Mounting Holes

- 4× M3 clearance (3.2 mm drill, NPTH) per module
- Position: 7 mm inset from PCB corners (minimum to clear 3.75 mm corner radius)
- 1×1 coordinates from origin (0,0): (7,7), (34.5,7), (7,34.5), (34.5,34.5)
- 1×2 coordinates: (7,7), (76.5,7), (7,34.5), (76.5,34.5)
- 1×3 coordinates: (7,7), (118.5,7), (7,34.5), (118.5,34.5)
- Copper clearance: 0.2 mm minimum from hole edge
- No net assignment (floating)

## Tube Layout (Fuse Tube Module)

- 3× 6×30 mm glass tubes vertical in 1×1 bin
- Bottom clips at y=5 mm, top clips at y=35 mm (30 mm spacing)
- Tube center X positions: 10 mm, 20.75 mm, 31.5 mm (all inside corner radius)
- LED position: ~35% up tube (y ≈ 13.5 mm from bottom clip)
- 4 tubes DO NOT fit (outer clips at ~39.5 mm exceed 37.75 mm corner limit)

## Sources

- Loftsmith Gridfinity dimensions guide
- Gridfinity Layout Tool size tables
- Zack Freedman original baseplate models