---
name: gridfinity-pcb-modules
description: "Design Gridfinity/DeckRail PCB modules with PCBWay output."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [PCB, KiCad, Gridfinity, manufacturing, hardware]
    related_skills: []
---

# Gridfinity PCB Module Design

## When to use

Designing a DeckRail-compatible PCB module that fits a Gridfinity bin, produces PCBWay-ready Gerbers, a LCSC-sourced BOM, and a browser-based virtual preview.

## Gridfinity mechanical spec

- Grid pitch: 42 mm x 42 mm
- Bin outside dimension: 42n - 0.5 mm (1x1 = 41.5 mm)
- Corner radius: 3.75 mm
- Height unit (1U): 7 mm
- PCB outline = bin size with 3.75 mm corner radius

## DeckRail bus spec

- 6 contacts, parallel bus: GND, +5V, SDA, SCL, INT, SPARE
- Modules MUST NOT add I2C pull-ups; Pi provides 1.8k to 3.3V
- Require slim, sturdy, screwless **front-press cartridges**: the module back approaches normal to the rail front and withdraws along the same axis. Adjacent modules must stay installed; reject interfaces requiring sideways insertion or release access between cartridges. Prefer existing stamped spring/leaf contacts on the rail against flat module-back pads, with asymmetric alignment keys, structural compression stops and a front/top-accessible release latch. Treat headers, screw-on carriers, slide-in USB-C cartridges and card-edge proposals as superseded docking concepts. Reversibility is optional and requires a verified electrical map and mechanical envelope; do not promise it from connector symmetry.
- Active module interface is front-press docking: module rear approaches rail front normal to the rail face, using commercial stamped spring contacts against rear pads, asymmetric locating keys, compression stops and front-access release. Reject a rigid toe/undercut requiring tilt or Y withdrawal as a straight-press substitute. No sideways insertion is acceptable with neighboring modules installed.
- Verify full-material locked rail/carrier booleans before any deformation proxy; never subtract broad latch zones or relax collision limits to make a broken mechanism pass. Partition actual mesh only to model compliant motion, then verify that partitions preserve all material. Test every translated cell with its proper coordinate datum.
- Test each left/right retention point independently against straight lift and edge-peel proxies; two catches on the same side can pass whole-cartridge lift checks while the opposite edge lifts in a real print. When doubling catches, verify practical simultaneous release rather than equating four accessible buttons with easy removal.
- Distinguish blind plastic pilot holes from through-bolt clearance holes. Through-mount revisions require head recesses, driver corridors, cartridge clearance and actual baseplate washer/nut access; retain source hole spacing but never imply generic baseplate access or threaded grip in a clearance bore.
- Give retention bounded nonzero Z travel while keeping both compressed and retained contact gaps within the selected spring working range. A zero-slack face coincidence is not a realistic print-fit design. Label manual dual-release Z insertion separately from unproven passive snap-in, and measure stop/key/hook planes from exported triangles rather than hardcoding the desired result.
- Check assembled contact coordinates and mirrored module-rear drawing independently; mirror the view, not the net assignment. A valid native pad coupon must fit the actual backplate contact-strip reservation, not merely the full module envelope.
- Provide low-profile ribbon interconnects at both rail ends, including 1×1, for rail chaining and a dedicated Pi adapter. Preserve pin identity through cable and connector orientation; verify electrical topology independently of the physical chain.
- Use existing 7 mm-inset M3 holes only for bench fixtures or explicitly retained hardware; do not substitute a screw-mounted flat plate for the requested cartridge dock.
- Rail sizing: support 1×1 through 1×5 with one parametric length definition and consistent connector/mount alignment; distinguish 42 mm cell pitch from the 42n − 0.5 mm module envelope. Treat connector geometry and clearances as design inputs to verify, not established compatibility.
- Local dimming: validate a linear potentiometer used as a shared cathode rheostat against total current and power dissipation. For N identical LED branches with individual resistor R and shared rheostat Rp, use I_total = (Vs − Vf)/(R/N + Rp); do not model Rp as independently added to every branch.

## Procedure

1. Define module spec and installation envelope first: size, function, power, protocol, front-press travel, neighbor clearance and accessible release. Compare exact manufacturer drawings for established compression contacts rather than inventing folded-metal springs; follow references/deckrail-bus.md for contact selection and verification.
2. Establish one shared mating contract before generating either side: assembled coordinate datum, numbered nets, contact centers, pad sizes, PCB surface planes, working gap, key locations and latch/stops. Generate rail-front and mirrored module-back views from that contract; test pin identity in assembled coordinates and reject incorrect rotations.
3. Create native KiCad schematic/PCB files for the selected rail contacts, module rear pads, module circuit and bypassing. Separate rear-pad test coupons from complete module designs; S-expression parsing alone is not KiCad import, DRC or validated circuitry.
4. Design the rail and cartridge together: locating keys must engage before electrical contact, stops must enforce the selected contact's working range, and the latch/guides must carry spring preload and structural loads without loading contact solder joints. Keep the contact region clear and preserve component, knob, ribbon-end and release access. Draw any retained mounting holes explicitly as NPTH; normal module docking remains screwless.
5. Custom footprints: draw once per family (DeckRail.pretty library)
6. Run ERC/DRC headless: kicad-cli sch erc, kicad-cli pcb drc
7. Export for PCBWay: gerbers, drill (includes NPTH), pos, bom
8. BOM: bom/BOM.md and bom/BOM.csv with LCSC parts; include mounting holes and potentiometer as line items; CSV format: Ref,Qty,Description,Value,Footprint,LCSC Part,Manufacturer,MPN,Unit Price,Notes
9. Virtual preview: standalone preview/index.html with canvas render and controls appropriate to the actual circuit. Follow references/preview-pattern.md for syntax, runtime, pixel, and mobile checks before claiming it works. Label animations requiring absent hardware as visual demos, not supported circuit behavior.
10. README: quick start, specs, circuit, PCBWay settings, roadmap
11. Deploy previews only with the required approval: inspect .github/workflows/pages.yml, enable Pages as appropriate, and verify the exact published revision renders in a browser after deployment. A successful workflow or readable page title does not verify a working canvas.
12. Report manufacturing readiness only after validating footprints against datasheets, connectivity, ERC/DRC reports, and the actual exported fabrication package. Otherwise identify the unverified gates; a BOM and visually plausible KiCad files alone are not manufacturing-ready.

## Pitfalls

- Verify video/content before assuming (YouTube was glass-fuse lamp, not ESP32)
- Gridfinity bin != grid pitch (bin is 0.5mm smaller)
- No I2C pull-ups on modules (Pi has 1.8k to 3.3V)
- 5V rail != Pi 5V pins (dock brings own USB-C power)
- Verify file syntax before treating extensions as proof of CAD: a .kicad_pcb containing JSON is a draft data model, not a native KiCad board; it cannot establish connector fit, ERC/DRC or fabrication readiness.
- For a wired rail fixture, keep connector pin numbering independent of mating-face orientation. Mark pin 1 and require physical continuity/isolation checks; software net-map tests only validate design data. Keep SPARE isolated from supply and GPIO when legacy documents conflict about its termination.
- Keep flat bench carriers distinct from Gridfinity-mating rails: explicit screw holes and a valid STL do not establish foot fit, docking, socket retention or strain relief.
- Custom footprints are mechanical (exact spacing)
- ENIG finish recommended for edge connector
- Height budget: 8U=56mm max, ~47mm for components
- Preview must be standalone (single HTML, no CDN)
- BOM LCSC numbers must exist in PCBWay library
- ERC/DRC must pass headless or fab will reject
- Mounting holes at 5 mm inset intersect 3.75 mm corner radius — use 7 mm inset minimum
- Right-angle connector at top edge requires horizontal pin array; vertical at left edge uses vertical pin array
- NPTH mounting holes must have no net assignment; copper clearance 0.2 mm from edge
- 3-tube layout: tube centers at x=10, 20.75, 31.5 mm (all inside 3.75 mm corner radius at clip height y=5/35)
- 4 tubes do NOT fit in 1×1 (outer clips fall outside corner radius)
- Potentiometer (Bourns 3386P): 3-pin TH footprint, pin 1 to common cathode net, pin 2 to GND, pin 3 NC; center at bottom edge (y≈24 mm) for knob clearance
- Verify each BOM identifier, footprint and price against the actual supplier and manufacturer datasheet; legacy potentiometer sourcing entries are draft claims, not proof of availability or correctness.
- Calculate preview dimming from the circuit topology; for identical branches sharing a cathode rheostat, relative current is (R/N)/(R/N + Rp). Distinguish physical current from perceptual glow styling.