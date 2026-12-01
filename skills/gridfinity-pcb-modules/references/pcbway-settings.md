# PCBWay Order Settings

## Standard Board Spec

| Parameter | Value |
|-----------|-------|
| Layers | 2 |
| Dimensions | Per module (41.5×41.5 mm for 1×1) |
| Thickness | 1.6 mm |
| Min Track/Space | 0.15 / 0.15 mm |
| Min Via | 0.2 mm drill / 0.45 mm annular |
| Min Hole | 0.3 mm |
| Copper Weight | 1 oz outer |
| Surface Finish | ENIG (gold) |
| Solder Mask | Green, both sides |
| Silkscreen | White, top only |
| Edge.Cuts | 0.15 mm line, rounded corners |
| Panelization | Single, or 4-up on 100×100 mm |

## Why ENIG

- DeckRail connector (J1) mates with baseplate pads
- HASL unevenness causes intermittent contact
- ENIG flat gold ensures reliable mating
- Cost premium ~$2-3 per 5-board order, worth it

## Assembly (Optional)

- SMD only: 0603 passives (R1, C1, etc.)
- TH parts (J1, fuse clips, LED) hand-solder
- Provide `pnp.csv` from `kicad-cli pcb export pos`
- Provide `bom.csv` from `kicad-cli pcb export bom`
- Assembly setup fee ~$15, ~$0.02/part
- 5 boards + assembly ~$20-25 total

## Gerber Checklist (pre-submit)

- [ ] F.Cu, B.Cu
- [ ] F.Mask, B.Mask
- [ ] F.SilkS
- [ ] F.Paste (for SMD assembly)
- [ ] Edge.Cuts
- [ ] Drill files (Excellon, metric, leading zeros) — **includes NPTH mounting holes + potentiometer pins**
- [ ] Netlist (IPC-D-356)
- [ ] BOM (CSV with LCSC parts) — **includes mounting holes + potentiometer as line items**
- [ ] Pick-and-place (CSV, top side SMD only)

## LCSC Part Sourcing

- Every BOM line must have LCSC Part number
- Generic parts: use LCSC "Generic" house numbers
- Mounting holes: no LCSC part, leave blank in BOM
- Potentiometer: LCSC C186123 (Bourns 3386P-1-102LF), verify stock
- Verify stock before freezing BOM
- PCBWay parts library = LCSC catalog
- If part not in LCSC, note "Manual procure" in BOM

## Cost Estimates (5 pcs, 2-layer, 1.6mm, ENIG)

| Module | PCB Fab | SMD Assembly | TH Parts | Total |
|--------|---------|--------------|----------|-------|
| Fuse Tube | ~$5 | ~$15 | ~$1 | ~$21 |
| Radio | ~$5 | ~$15 | ~$3 | ~$23 |
| Glass | ~$5 | ~$15 | ~$2 | ~$22 |
| Word | ~$8 | ~$20 | ~$5 | ~$33 |
| Dock | ~$5 | ~$15 | ~$2 | ~$22 |

Panelize 1×1 modules 4-up on 100×100 mm to share fab cost.

Fuse Tube v2.1 (3-tube + pot): TH parts include 3× fuse clips, 3× LEDs, 1× pot — hand-solder estimate ~$2.50.

## Shipping
- Standard: 5-7 business days after payment
- Express: 2-3 days (extra $15-20)
- Combine multiple modules in one order to save shipping