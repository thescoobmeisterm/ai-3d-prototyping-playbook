# Example projects

The six projects covered in the talk. All are test-fit prototypes unless noted. Images are in `../deck/assets/`.

## 1. Clock part from photos
![Clock chime selector](../deck/assets/clock-six-views.png)
A chime-selector cam rebuilt from photos plus one caliper measurement (63 mm). The outline was traced and scaled, and the cams were swept in about 40 lines of Python. Rev 2 fixed the mount after the end-view render showed a side-entry slot. Script: [`scripts/examples/clock_chime_selector.py`](../scripts/examples/clock_chime_selector.py).

[Original clock selector and test print](../deck/assets/clock-print.jpg)

## 2. InMoov Petit leg modifications
![InMoov leg joints](../deck/assets/inmoov-leg-joints.png)
Joint connectors (aligned and 90°-twisted) fused from the original STLs at source scale, plus feet v1 → v2 (opened toe bracket, 5 mm sole) that keep the original pivot ears. The source files were never modified.

## 3. Badgeware Cyberdeck design
![Cyberdeck V2](../deck/assets/cyberdeck-tufty.png)
Screw-fastened armour for the Pimoroni Tufty, Badger and Blinky 2350, styled after a concept image. 344,930 reference-surface samples show zero penetration across all three boards.

[First Badgeware competition enclosure print](../deck/assets/cyberdeck-print.jpg)

## 4. GrowBot saddle
![GrowBot saddle v2](../deck/assets/growbot-saddle-v2-phone.png)
A phone mount for a robot vacuum. v1 fitted but looked like a blob; v2 is a Western saddle (horn, pommel, cantle, skirts) at 122 × 75.4 × 57.5 mm. Print the slot coupon first.

## 5. Image → 3D basketball chair
![Finished basketball chair print](../deck/assets/basketball-chair-colored-print.jpg)

ChatGPT Image generated a concept from the prompt below. The image went into [Hyper3D’s Rodin workspace](https://hyper3d.ai/workspace/rodin) to generate the mesh. The maker assigned colors in Anycubic Slicer, then printed the miniature. See the [concept](../deck/assets/basketball-chair-source.jpg), [Rodin mesh](../deck/assets/basketball-chair-mesh.jpg), and [print holding a plush basketball](../deck/assets/basketball-chair-print.jpg).

> Make an image of a 3d printed basketball hoop chair. The net is the legs rim the seat and the backboard the back of the chair

## 6. Cyberdeck circuit cartridges & rails (DeckRail)
![DeckRail R4](../deck/assets/deckrail-r4-assembly.png)
Gridfinity-sized circuit cartridges on a 6-wire bus. Version history: screw carriers (V1) → front-press cartridges using Harwin S7221-45R spring contacts and four independent catches (R4, 215 mesh checks pass). The fuse-tube module includes KiCad files, a BOM and a browser preview.

![Physical DeckRail test prints](../deck/assets/deckrail-print.jpg)

Physical rail and cartridge test prints. The exact revision and fit results aren’t documented here.

Copper inspection renders from the unpowered prototype’s native KiCad files: [rail PCB, top](../deck/assets/deckrail-pcb-rail.png) and [cartridge PCB, bottom](../deck/assets/deckrail-pcb-rear.png). These are not fabrication plots.

Add yours: drop a PNG in `deck/assets/` and a section here.
