# KiCad Project Template

## Standard Net Classes

| Class | Track Width | Via Drill | Via Size | Clearance |
|-------|-------------|-----------|----------|-----------|
| Default | 0.2 mm | 0.2 mm | 0.45 mm | 0.15 mm |
| Power | 0.5 mm | 0.3 mm | 0.6 mm | 0.25 mm |

## Layer Stackup (2-layer)

- Thickness: 1.6 mm
- Outer copper: 1 oz (35 µm)
- Inner copper: N/A
- Solder mask: Both sides
- Finish: ENIG (recommended for edge connector)
- Silkscreen: Top only (white)

## Standard Project Files

### `<module>.kicad_pro`
- Net classes: Default, Power
- DRC rule severities: all error except zone_empty (warn), pin_not_connected (warn)
- Page size: A4
- Schematic ERC: standard pin config matrix

### `<module>.kicad_sch`
- Title block: company="Gridfinity Hardware", rev="1.0", date=YYYY-MM-DD
- Sheets: single Root sheet
- Net name format: empty (use net labels)
- Symbol libs: Device, Connector (standard KiCad)

### `<module>.kicad_pcb`
- Board outline: bin size (42n - 0.5 mm) with 3.75 mm corner radius
- Layers: F.Cu, B.Cu, F.Mask, B.Mask, F.SilkS, B.SilkS, F.Paste, B.Paste, Edge.Cuts
- Grid: 0.25 mm
- Zone: GND pour on F.Cu, priority 0, hatch 0.5 mm gap
- Tracks: Power class for VCC_5V, LED_ANODE; Default for others
- Mounting holes: 4× NPTH pads at 7 mm inset from corners, net code 0, 6 mm pad, 3.2 mm drill

## Standard Nets (every module)

| Net Code | Name | Class |
|----------|------|-------|
| 1 | GND | Power |
| 2 | VCC_5V | Power |
| 3 | SDA | Default |
| 4 | SCL | Default |
| 5 | INT | Default |
| 6 | SPARE | Default |
| 7+ | Module-specific | Default/Power |

## Headless Commands

```bash
# ERC
kicad-cli sch erc <module>.kicad_sch

# DRC
kicad-cli pcb drc <module>.kicad_pcb

# Gerbers + Drill
mkdir -p gerbers
kicad-cli pcb export gerbers <module>.kicad_pcb --output gerbers/
kicad-cli pcb export drill <module>.kicad_pcb --output gerbers/

# Pick-and-place (SMD only, top side)
kicad-cli pcb export pos <module>.kicad_pcb --output gerbers/pnp.csv --format csv --side top

# BOM
kicad-cli pcb export bom <module>.kicad_pcb --output gerbers/bom.csv --format csv
```

## Standard Nets (every module)

| Net Code | Name | Class |
|----------|------|-------|
| 1 | GND | Power |
| 2 | VCC_5V | Power |
| 3 | SDA | Default |
| 4 | SCL | Default |
| 5 | INT | Default |
| 6 | SPARE | Default |
| 7+ | Module-specific | Default/Power |
| 0 | (unconnected, for NPTH mounting holes) | — |

## Custom Footprint Naming

- `DeckRail:PinHeader_1x06_P2.54mm_Vertical` — shared connector, vertical
- `DeckRail:PinHeader_1x06_P2.54mm_RightAngle` — shared connector, right-angle
- `DeckRail:FuseHolder_6x30mm_Clip` — fuse tube clips (pair, 30 mm spacing)
- `DeckRail:LED_D5.0mm_Edison_Glass` — Edison LED (2-pin TH, 3 mm pitch)
- `DeckRail:OLED_0.96in_I2C` — SSD1306 module
- `DeckRail:TouchPad_9x_CYBERDECK` — 9-pad touch array
- `DeckRail:MountingHole_M3_3.2mm` — M3 clearance hole, 6 mm pad, NPTH

Save to local library `DeckRail.pretty` for reuse across modules.