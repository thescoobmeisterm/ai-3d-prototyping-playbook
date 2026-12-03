# AI × 3D Prototyping Playbook

Skills, prompts and scripts from our design.ai talk **"From clicks to prompts"**: how we use AI agents, reusable skills, Blender and small Python scripts to prototype 3D parts for circuit boards, robots, clock parts and more.

![Clock chime selector Rev 2: six inspection views of the exported STL](deck/assets/clock-demo-inspection.jpg)

## Example projects

1. Reproducing a clock part from photos
2. InMoov Petit leg modifications
3. Badgeware Cyberdeck enclosure design
4. GrowBot saddle (robot-vacuum phone mount)
5. Image → 3D basketball chair
6. Cyberdeck circuit cartridges & rails (DeckRail)

See [`examples/`](examples/) for details.

## The idea in one line

Describe the part → an agent writes the geometry **as code** → the script proves it's a printable solid → headless Blender renders the exact export → print a small fit coupon → put what you learned back into a **skill**.

## What's here

| Folder | What it is |
|---|---|
| [`deck/`](deck/) | The talk (`.pptx` + `.pdf`) and `build_deck.py`, the script that generates it |
| [`skills/`](skills/) | `SKILL.md` playbooks an agent loads when a task matches. Drop them into Claude Code (`~/.claude/skills/`), Hermes (`~/.hermes/skills/`) or any agent that reads markdown skills |
| [`prompts/`](prompts/) | Fill-in-the-blank prompts for each workflow |
| [`scripts/`](scripts/) | `mesh_check.py`, `render_inspection.py` and runnable examples |
| [`docs/models.md`](docs/models.md) | Which AI models to use, by job |
| [`docs/`](docs/) | The workflow, which AI models to use, then-vs-now, Blender MCP (future addition) |

## Try it in three commands

Needs [uv](https://docs.astral.sh/uv/) and Blender 4.2+ on your PATH.

```bash
# 1  generate a parametric part (edit a number, re-run = a new revision)
uv run --with manifold3d --with trimesh --with numpy --with networkx --with scipy \
  scripts/examples/parametric_bracket.py --width 30 --leg 40 --out out/bracket.stl

# 2  prove it's one watertight, printable solid
uv run --with trimesh --with numpy --with networkx --with scipy scripts/mesh_check.py out/bracket.stl

# 3  render a six-view inspection sheet of the exact export
blender -b -P scripts/render_inspection.py -- out/bracket.stl out/inspection
```

## Skills included

- **ai-3d-prototyping-workflow** – the end-to-end loop; start here.
- **[parametric-design](skills/parametric-design/SKILL.md)** – build rerunnable designs with measured interfaces, named parameters, and regression checks across variants.
- **[multicolor-print-exports](skills/multicolor-print-exports/SKILL.md)** – split solids into named materials; export and verify one multipart 3MF and aligned per-material STLs.
- **blender-inspection-renders** – consistent six-view sheets of the exact STL from agent-written Blender scripts.
- **printable-accessory-design** – mounts, fitted accessories, robot parts, revising existing STLs, fit coupons.
- **procedural-model-regression** – photo-derived parts and revision checks; Three.js procedural models.
- **gridfinity-pcb-modules** – Gridfinity-sized PCB modules on a 6-wire bus: KiCad, BOM, PCBWay, browser previews, press-fit docking.

These are real working skills, lightly edited for sharing. Some rules reference specific projects; they're kept because the *why* is the useful part.

## Rebuild the deck

```bash
uv run --with python-pptx --with pillow deck/build_deck.py
soffice --headless --convert-to pdf --outdir deck deck/ai-3d-prototyping.pptx
```

## Status: Blender MCP

Every Blender step in the example projects was an agent-written `bpy` script run headless. [Blender MCP](https://github.com/ahujasid/blender-mcp) is installed but not yet connected to our agents. It's listed as a **future addition**; see [docs/blender-mcp-setup.md](docs/blender-mcp-setup.md) for the expected benefits.

## Contributing

Got a skill you paid for with a failed print, or a prompt that worked first try? See [CONTRIBUTING.md](CONTRIBUTING.md) and open a PR.

## License

MIT. Project images in `deck/assets/` are our own prototype renders; nothing here is a verified, production-ready part — print the fit coupon first.
