# DeckRail Bus Specification

## Physical

- **Legacy prototype connector**: 1×6, 2.54 mm header; not an approved cartridge docking interface.
- **Pin 1 marker**: Square pad (GND); this marks orientation but provides no mechanical keying.
- **Orientation**: Confirm the actual plug/socket mating direction, footprint and datasheet before fixing socket geometry. Mirrored mating-face views can reverse apparent ordering.
- **Logical pin numbering** (do not infer left/right from an illustration):
  1. GND
  2. +5 V
  3. SDA
  4. SCL
  5. INT
  6. SPARE

## Electrical

- **Logic level**: 3.3 V (Pi GPIO)
- **I²C pull-ups**: 1.8 kΩ to 3.3 V **on Pi only** (GPIO 2/3)
- **Modules MUST NOT add pull-ups** — breaks rise time, loads bus
- **INT line**: Open-drain, active-low; modules may assert to wake Pi
- **SPARE**: V1 fixture carries this between sockets only; isolate it from ground, supply and Pi GPIO. Legacy grounding/GPIO descriptions conflict and must not be used without reconciliation.
- **5 V rail**: Sourced from dock USB-C, NOT Pi 5 V header pins
- **Current budget**: External 5 V supply, wiring, protection and connector ratings set the module power budget. Pi GPIO signal-current limits are not a rail-power budget; never power these modules from GPIO signal outputs.

## Topology

- **Parallel bus**, not daisy-chained
- Any module in any cell sees same signals
- Order does not matter
- Dock breaks out SDA/SCL/INT to Pi physical header pins 3, 5 and 7, plus common ground. Leave SPARE isolated from Pi in the initial fixture.
- Physical rail-to-rail chaining does not change the custom bus's parallel topology. If changing to actual USB, redesign the topology around hubs and defined upstream/downstream ports rather than paralleling USB data pairs.

## Mounting

- Use screwless front-press docking for the active cartridge interface; reserve M3 holes for bench fixtures or explicitly retained internal assembly.
- Engage asymmetric locating features before the electrical contacts can touch. Carry shear/bending through the housing and stop surfaces; use a positive latch to oppose spring preload.
- Keep release operation accessible from the front or exposed rail edge with adjacent modules installed. A latch reachable only between cartridges fails the installation requirement.
- For retained bench holes, the draft pattern is four 3.2 mm NPTH bores at (7,7), (34.5,7), (7,34.5), (34.5,34.5) mm per cell. Verify screw-head, component and copper clearances independently; hole-center placement alone does not establish clearance.

## Current Budget per Module

Calculate rail current from all installed loads and verify supply, protection, wiring and connector ratings. Keep shared 5 V steady for logic modules; do not globally PWM it with ESP32/OLED modules attached.

**LED current formula**: I = (5 V - Vf) / R_limit
- Example (Fuse Tube): Vf ≈ 2.2 V, R = 330 Ω → I ≈ 8.5 mA
- PWM dimming on 5 V rail reduces average current proportionally
- Module spec should list typical and max current

## I²C Address Allocation

| Module | Address (7-bit) | Notes |
|--------|-----------------|-------|
| Fuse Tube | N/A | No I²C |
| Radio (ESP32-C3) | 0x20 | Configurable via strap |
| Glass (OLED) | 0x3C | SSD1306 default |
| Word (Touch) | 0x5A | MPR121 default |
| Dock | N/A | Bus master |

Address conflicts resolved by strap options or secondary I²C bus.

## Dock Pinout to Pi

| DeckRail | Pi GPIO Header | Pi Pin |
|----------|----------------|--------|
| GND | GND | 6, 9, 14, 20, 25, 30, 34, 39 |
| +5 V | — | Not connected to Pi |
| SDA | GPIO 2 (SDA1) | 3 |
| SCL | GPIO 3 (SCL1) | 5 |
| INT | GPIO 4 (GPCLK0) | 7 |
| SPARE | Isolated in V1 | Not connected |

## Cartridge contact selection and verification

1. Reject candidates that fail the required motion before comparing electrical features. Modules press normal to the rail face and cannot need sideways travel because neighboring cells may be occupied. Use established stamped spring contacts against flat pads as the preferred candidate, not a newly designed metal spring. Manufacturer range: https://www.harwin.com/ezi-range/spring-contacts . Framework's slide-in enclosure is a useful comparison, not the active mechanical reference.
2. Retrieve the exact selected contact drawing and distinguish free height, recommended working height, minimum working height and internal overload-stop position. For a candidate such as Harwin S7221-45R, consult https://www.harwin.com/products/S7221-45R ; the retrieved drawing specifies 1.23 mm free, 0.90 mm recommended working and 0.63 mm recommended minimum height. Treat these as part-specific values to recheck, not a frozen dock standard. If a PDF has no extractable text, render it with `pdftoppm -scale-to 2000 -png -singlefile INPUT.pdf OUTPUT` and inspect the dimensioned drawing before making a footprint.
3. Define one assembled-coordinate mating contract for both PCBs and the enclosure. Generate front-facing rail and rear-facing module drawings; mirror the rear view without changing electrical pin identity. Test the complete map, including reversed-orientation rejection and both ribbon endpoints. Keep inactive module contacts unconnected rather than grounding reserved signals.
4. Budget the complete seated gap from actual PCB thickness, flatness, mounts and printing tolerances. Use structural stops and measured/shimmed supports to hold the recommended working range; the contact's internal positive stop is damage protection, not the normal seating datum. Use force curves or measurements to size the latch: a datasheet minimum contact force times the contact count is only a preload lower bound, not a safe maximum-force rating.
5. Build one dummy module and single-cell dock before a long rail. Reload exported STLs; check watertightness, connected solids, bounds, assembled interference, key engagement before contact, clear contact region and front-access release with an adjacent dummy fitted. Distinguish rigid geometry checks from unverified flexure strain, print creep, retention force and cycle life. Render the actual meshes from assembled, exploded and mating-face views.
6. Validate electrical prototypes separately: a rear-pad coupon is not a spring-contact PCB or a complete LED module. Native KiCad parsing verifies syntax structure only; run actual KiCad import/DRC, inspect footprints and connectivity, and export fabrication files before claiming PCB readiness. Test unpowered continuity/isolation and then controlled power-up on the real assembly. Keep cartridge insertion/removal power-off until sequencing and hot-plug protection are verified.

### Protocol and alternative-connector guardrails

- Decide the protocol before repurposing a connector. USB-C is not a generic six-wire bus: actual USB requires USB devices/bridges, hubs and defined upstream/downstream roles; arbitrary I²C wiring is not USB-compatible.
- Define the requested flip axis and verify mechanical envelope plus pin map. USB-C reversal is about the insertion axis, not arbitrary cartridge rotation; polarized magnetic docking families are not inherently reversible either.
- Verify mating-pad finish for repeated spring wiping/compression against the contact manufacturer's guidance; a gold-colored render or ENIG fabrication option alone does not establish wear life.

## Sources

- Raspberry Pi GPIO documentation (3.3 V logic, 1.8 kΩ pull-ups on pins 3/5)
- Gridfinity baseplate pin pad layout