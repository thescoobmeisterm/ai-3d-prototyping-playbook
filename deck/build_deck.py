"""Build the design.ai talk deck.

    uv run --with python-pptx --with pillow deck/build_deck.py

Writes deck/ai-3d-prototyping.pptx. Images come from deck/assets/.
"""
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = Path(__file__).parent
A = HERE / "assets"
OUT = HERE / "ai-3d-prototyping.pptx"
REPO = "github.com/thescoobmeisterm/ai-3d-prototyping-playbook"

BG = RGBColor(0x0E, 0x14, 0x24)
PANEL = RGBColor(0x18, 0x22, 0x38)
PANEL2 = RGBColor(0x22, 0x2E, 0x4A)
INK = RGBColor(0xF1, 0xF4, 0xF9)
MUTED = RGBColor(0x9A, 0xA7, 0xBF)
AMBER = RGBColor(0xF4, 0xA2, 0x61)
TEAL = RGBColor(0x2A, 0xC4, 0xB0)
CORAL = RGBColor(0xE7, 0x6F, 0x51)
FONT = "Arial"
MONO = "Consolas"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
SW, SH = 13.333, 7.5


def new_slide(notes=""):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def box(s, x, y, w, h, fill=PANEL, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(1.5)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    sh.shadow.inherit = False
    return sh


def text(s, x, y, w, h, runs, size=18, color=INK, bold=False, font=FONT, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, spacing=1.1):
    """runs: str or list of paragraphs; a paragraph is str or list of (text, overrides) tuples."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = spacing
        parts = para if isinstance(para, list) else [(para, {})]
        for t, o in parts:
            r = p.add_run(); r.text = t
            f = r.font; f.name = o.get("font", font); f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.italic = o.get("italic", False)
            f.color.rgb = o.get("color", color)
        if isinstance(para, list) and para and para[0][1].get("space_after") is not None:
            p.space_after = Pt(para[0][1]["space_after"])
    return tb


def bullets(s, x, y, w, h, items, size=17, color=INK, bullet="▸", bcolor=TEAL, gap=8):
    paras = []
    for it in items:
        if isinstance(it, tuple):  # (bold lead, rest)
            paras.append([(f"{bullet}  ", {"color": bcolor, "space_after": gap}), (it[0], {"bold": True}), (it[1], {"color": MUTED})])
        else:
            paras.append([(f"{bullet}  ", {"color": bcolor, "space_after": gap}), (it, {})])
    return text(s, x, y, w, h, paras, size=size, color=color)


def title(s, kicker, heading, sub=None):
    text(s, 0.6, 0.35, 10, 0.4, kicker.upper(), size=13, color=AMBER, bold=True)
    text(s, 0.6, 0.68, 12.2, 0.9, heading, size=34, bold=True)
    if sub:
        text(s, 0.6, 1.45, 12.2, 0.5, sub, size=17, color=MUTED)


def image(s, name, x, y, w, h, frame=True, pad=0.08):
    """Fit image inside the box, centred, preserving aspect."""
    p = A / name
    iw, ih = Image.open(p).size
    if frame:
        box(s, x, y, w, h, fill=PANEL2)
        x, y, w, h = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    scale = min(w / iw, h / ih)
    dw, dh = iw * scale, ih * scale
    return s.shapes.add_picture(str(p), Inches(x + (w - dw) / 2), Inches(y + (h - dh) / 2), Inches(dw), Inches(dh))


def caption(s, x, y, w, t, color=MUTED, size=12, align=PP_ALIGN.LEFT):
    text(s, x, y, w, 0.35, t, size=size, color=color, align=align)


def footer(s, n):
    text(s, 0.6, 7.05, 8, 0.3, "AI × 3D Prototyping  ·  design.ai", size=10, color=MUTED)
    text(s, 11.7, 7.05, 1.1, 0.3, str(n), size=10, color=MUTED, align=PP_ALIGN.RIGHT)


# 1 ─ Title ------------------------------------------------------------------
s = new_slide("Open with the punchline: we stopped dragging primitives around and started describing parts, "
              "letting an agent write the geometry as code, and making it prove the result before we print. "
              "Everything in this talk — skills, prompts, scripts — is in the repo on the last slide.")
image(s, "cyberdeck-tufty.png", 7.2, 0.0, 6.13, 7.5, frame=False)
box(s, 0, 0, 7.6, 7.5, fill=BG, shape=MSO_SHAPE.RECTANGLE)
text(s, 0.7, 1.2, 6.6, 0.4, "DESIGN.AI  ·  TALK", size=14, color=AMBER, bold=True)
text(s, 0.7, 1.7, 6.8, 2.4, [[("From clicks", {})], [("to prompts", {"color": TEAL})]], size=58, bold=True, spacing=0.95)
text(s, 0.7, 3.75, 6.5, 1.4, "How we use AI agents, reusable skills, Blender MCP and scripts to prototype "
     "3D parts for circuit boards, robots, clocks and more.", size=19, color=MUTED)
box(s, 0.7, 5.45, 0.08, 0.9, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)
text(s, 0.95, 5.4, 6.6, 1.0, [[("DVGPro", {"bold": True, "size": 18})], [(REPO, {"color": MUTED, "size": 13, "font": MONO})]])

# 2 ─ What we've made ---------------------------------------------------------
s = new_slide("Quick tour of real outputs. Every one of these started as a sentence, a photo or a product page — "
              "not a CAD session. Each was delivered as STL + the script that made it + an inspection sheet.")
title(s, "What we've made", "Real parts, made by describing them")
tiles = [
    ("clock-six-views.png", "Clock chime selector", "from a photo"),
    ("inmoov-foot-v2.png", "InMoov Petit robot feet", "v1 → v2"),
    ("growbot-saddle-v2.png", "GrowBot phone saddle", "robot mount"),
    ("cyberdeck-v2-sheet.png", "Badgeware Cyberdeck", "board armour"),
    ("fusetube-pcb.png", "DeckRail Fuse-Tube PCB", "KiCad"),
    ("deckrail-assembly.png", "DeckRail press-fit dock", "spring contacts"),
]
tw, th = 3.85, 2.0
for i, (img, name, sub) in enumerate(tiles):
    x = 0.6 + (i % 3) * (tw + 0.3); y = 1.85 + (i // 3) * (th + 0.6)
    image(s, img, x, y, tw, th)
    text(s, x, y + th + 0.05, tw, 0.5, [[(name, {"bold": True, "size": 14}), ("  " + sub, {"color": MUTED, "size": 12})]])
footer(s, 2)

# 3 ─ Then ---------------------------------------------------------------------
s = new_slide("This is how we used to work — Tinkercad for quick stuff, Blender for anything organic. "
              "The picture is literally that: hand-placed primitives, a wall that's 1.5° off, a hole cylinder hanging "
              "over the edge. Nothing wrong with these tools; the problem is the knowledge lived in clicks.")
title(s, "Then", "Modeling by hand in Tinkercad & Blender")
image(s, "oldway.png", 0.6, 1.75, 6.6, 4.75)
caption(s, 0.6, 6.55, 6.6, "Hand-placed primitives: note the tilted wall and the hole hanging off the edge.")
bullets(s, 7.6, 1.85, 5.2, 4.8, [
    ("Calipers, sketches, guesswork ", "— dimensions on paper, copied in by hand"),
    ("Drag, snap, group ", "— boxes + 'hole' cylinders in Tinkercad; push/pull & booleans in Blender"),
    ("Eyeball alignment ", "— small offsets survive until the print"),
    ("Export → slice → print → fail ", "— first real check is a 3-hour print"),
    ("Change one size = redo the clicks ", "— no parameters, no history worth keeping"),
    ("Knowledge in one person's head ", "— the next project starts from zero"),
], size=16)
footer(s, 3)

# 4 ─ Now: pipeline -----------------------------------------------------------------
s = new_slide("The new loop. The key shift: geometry is code, so it's diffable, parametric and re-runnable — and "
              "the agent must verify and render the exact exported file before a human looks at it. "
              "Skills are loaded at the 'agent' step and carry everything we learned last time.")
title(s, "Now", "Describe → script → verify → render → print", "The agent writes geometry as code and has to prove it before we spend filament.")
steps = [
    ("1", "Brief", "Photo, product page, sketch or sentence. Known dims + what it mates with.", AMBER),
    ("2", "Agent + skill", "Hermes / Claude Code / Codex loads the matching SKILL.md playbook.", TEAL),
    ("3", "Script", "Parametric Python: manifold3d, trimesh, shapely, bpy, KiCad files.", TEAL),
    ("4", "Verify", "Watertight, one body, extents, clearances along the insertion axis.", TEAL),
    ("5", "Render", "Headless Blender six-view sheet of the exact STL. Blender MCP for live look-dev.", TEAL),
    ("6", "Fit coupon", "Print the small test first. Measure, change one parameter, re-run.", AMBER),
]
cw = 1.95
for i, (n, h, d, c) in enumerate(steps):
    x = 0.6 + i * (cw + 0.12)
    box(s, x, 2.35, cw, 3.55, fill=PANEL)
    box(s, x, 2.35, cw, 0.09, fill=c, shape=MSO_SHAPE.RECTANGLE)
    text(s, x + 0.18, 2.6, cw - 0.3, 0.7, n, size=34, bold=True, color=c)
    text(s, x + 0.18, 3.35, cw - 0.3, 0.5, h, size=18, bold=True)
    text(s, x + 0.18, 3.9, cw - 0.32, 2.0, d, size=13, color=MUTED)
arrow = s.shapes.add_shape(MSO_SHAPE.U_TURN_ARROW, Inches(0.6), Inches(6.05), Inches(12.1), Inches(0.75))
arrow.rotation = 180; arrow.fill.solid(); arrow.fill.fore_color.rgb = PANEL2; arrow.line.fill.background()
text(s, 0.6, 6.15, 12.1, 0.5, "Lessons from every print go back into the skill  →  the next part starts smarter",
     size=15, color=AMBER, bold=True, align=PP_ALIGN.CENTER)
footer(s, 4)

# 5 ─ Then vs Now ----------------------------------------------------------------
s = new_slide("Side-by-side. Emphasise 'change a dimension' and 'knowledge reuse' — those are where the time actually goes.")
title(s, "Then vs now", "What actually changed")
rows = [
    ("Input", "Calipers + memory", "Photo, datasheet, product page, sentence"),
    ("Geometry", "Clicked primitives", "Parametric script you can diff and re-run"),
    ("Change a size", "Redo the model", "Edit one number, regenerate"),
    ("First check", "The print", "Mesh checks + six-view render in seconds"),
    ("Documentation", "None / screenshots", "README, measurement guide, inspection sheet"),
    ("Reuse", "In someone's head", "Skills + prompts anyone (or any agent) can load"),
]
box(s, 0.6, 1.8, 12.1, 0.55, fill=PANEL2)
text(s, 0.85, 1.87, 3, 0.4, "", size=14)
text(s, 3.6, 1.86, 4.2, 0.45, "THEN — Tinkercad / Blender", size=14, bold=True, color=CORAL)
text(s, 8.0, 1.86, 4.6, 0.45, "NOW — agent + skills + scripts", size=14, bold=True, color=TEAL)
for i, (k, a, b) in enumerate(rows):
    y = 2.45 + i * 0.72
    box(s, 0.6, y, 12.1, 0.64, fill=PANEL if i % 2 == 0 else BG)
    text(s, 0.85, y + 0.12, 2.6, 0.45, k, size=16, bold=True, color=AMBER)
    text(s, 3.6, y + 0.12, 4.2, 0.45, a, size=16, color=MUTED)
    text(s, 8.0, y + 0.12, 4.6, 0.45, b, size=16)
footer(s, 5)

# 6 ─ Toolkit ----------------------------------------------------------------------
s = new_slide("The stack. Nothing exotic: an agent, markdown skills, Blender (both live via MCP and headless), "
              "and a handful of Python geometry libraries. KiCad for boards. Our slicer and printer at the end.")
title(s, "The toolkit", "Small, boring, composable tools")
cards = [
    ("AI agent", "Hermes, Claude Code, Codex. Reads the brief, loads skills, writes & runs code.", AMBER),
    ("Skills", "SKILL.md playbooks: procedure + pitfalls + checks. Version-controlled know-how.", AMBER),
    ("Blender MCP", "Agent drives a live Blender scene through an add-on socket: inspect, materials, look-dev.", TEAL),
    ("Headless Blender", "blender -b -P render.py — repeatable six-view inspection sheets of the exact STL.", TEAL),
    ("Python geometry", "manifold3d (CSG), trimesh (checks), shapely (2D outlines), numpy.", TEAL),
    ("Boards & previews", "KiCad files, BOM CSVs, browser previews of PCBs and LED behaviour.", TEAL),
    ("uv", "uv run --with … — every script declares its deps; nothing to install by hand.", MUTED),
    ("Slicer + printer", "Still the final judge. Fit coupons first, full parts second.", MUTED),
]
for i, (h, d, c) in enumerate(cards):
    x = 0.6 + (i % 4) * 3.07; y = 1.85 + (i // 4) * 2.5
    box(s, x, y, 2.9, 2.3, fill=PANEL)
    box(s, x + 0.25, y + 0.3, 0.45, 0.07, fill=c, shape=MSO_SHAPE.RECTANGLE)
    text(s, x + 0.22, y + 0.5, 2.5, 0.5, h, size=19, bold=True)
    text(s, x + 0.22, y + 1.02, 2.5, 1.25, d, size=13, color=MUTED)
footer(s, 6)

# 7 ─ Skills ------------------------------------------------------------------------
s = new_slide("Skills are the secret weapon. A skill is just a markdown file with frontmatter the agent loads when a task matches. "
              "Every time a print fails or a review catches something, the fix becomes a rule in the skill. "
              "These quotes are verbatim from our skills, each one paid for with a bad print or a wrong assumption.")
title(s, "Skills", "Every failed print becomes a rule")
box(s, 0.6, 1.8, 5.6, 4.9, fill=RGBColor(0x0A, 0x0F, 0x1C), line=PANEL2)
code = [
    [("---", {"color": MUTED})],
    [("name: ", {"color": TEAL}), ("printable-accessory-design", {})],
    [("description: ", {"color": TEAL}), ("Use when designing", {})],
    [("  printable mounts and fitted accessories.", {})],
    [("---", {"color": MUTED})],
    [("## Procedure", {"color": AMBER, "bold": True})],
    [("1. Establish the simplest mechanical", {})],
    [("   brief before modeling …", {})],
    [("2. Use manufacturer dimensions, not", {})],
    [("   retailer packaging sizes …", {})],
    [("## Pitfalls", {"color": AMBER, "bold": True})],
    [("- A watertight mesh can still contain", {})],
    [("  multiple disconnected bodies …", {})],
]
text(s, 0.85, 2.0, 5.2, 4.6, code, size=14, font=MONO, color=INK, spacing=1.05)
quotes = [
    "“Watertightness checks the mesh, not the fit.”",
    "“Print the fit coupon FIRST.”",
    "“Preserve an uploaded mesh unchanged as the source.”",
    "“Mirror the view, not the net assignment.”",
    "“Do not infer assembly orientation from a filename or export Z axis.”",
]
for i, q in enumerate(quotes):
    y = 1.85 + i * 0.97
    box(s, 6.6, y, 6.1, 0.82, fill=PANEL)
    box(s, 6.6, y, 0.08, 0.82, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)
    text(s, 6.85, y + 0.08, 5.7, 0.7, q, size=16, anchor=MSO_ANCHOR.MIDDLE)
footer(s, 7)

# 8 ─ Case: clock -----------------------------------------------------------------------
s = new_slide("Clock chime selector. A small cam part from a clock movement, no drawing available. The agent digitised the outline "
              "from a photo, scaled it from one known length (63 mm), swept the cam ramps and built the part in ~40 lines of Python. "
              "Rev 2 exists because the end-view inspection showed the mounting slot was a blind pocket — the skill now says: "
              "inspect the end and underside before choosing a cut. We also generated a measurement guide so the owner could confirm dims.")
title(s, "Case study · clock parts", "A chime-selector cam, rebuilt from a photo")
image(s, "clock-six-views.png", 0.6, 1.8, 5.4, 4.75)
image(s, "clock-measure-outline.png", 6.25, 1.8, 6.45, 2.2)
caption(s, 6.25, 4.03, 6.45, "Measurement guide the agent generated so the owner can confirm checkpoints with calipers.")
bullets(s, 6.25, 4.45, 6.45, 2.4, [
    ("Photo → outline ", "digitised, scaled from one measured length"),
    ("~40 lines of Python ", "manifold3d CSG, exports one watertight solid"),
    ("Rev 2 ", "end-view check revealed a blind pocket → side-entry slot"),
], size=15, gap=6)
footer(s, 8)

# 9 ─ Case: robotics ----------------------------------------------------------------------
s = new_slide("Robotics. InMoov Petit feet: v1 vs v2 generated from build_feet_v1/v2.py, rendered with the same headless Blender script "
              "so revisions compare like-for-like. GrowBot saddle: phone mount for a robot vacuum — product identified from a screenshot, "
              "manufacturer dims used, and a tiny slot coupon to print first. Honest framing: valid meshes ≠ a walking robot.")
title(s, "Case study · robotics", "Robot feet, joints and a robot-vacuum saddle")
image(s, "inmoov-foot-v1.png", 0.6, 1.8, 3.0, 2.55)
image(s, "inmoov-foot-v2.png", 3.75, 1.8, 3.0, 2.55)
caption(s, 0.6, 4.38, 6.15, "InMoov Petit foot v1 → v2: same render script, so revisions compare like-for-like.")
image(s, "inmoov-leg-joints.png", 0.6, 4.8, 3.0, 1.95)
image(s, "growbot-saddle-v2.png", 3.75, 4.8, 3.0, 1.95)
bullets(s, 7.1, 1.85, 5.6, 5.0, [
    ("Start from existing STLs ", "— keep the original untouched, measure bounds & bodies first"),
    ("Preserve interfaces ", "— servo-hole spacing and pivots stay; only the contour changes"),
    ("Saddle from a screenshot ", "— exact case identified, manufacturer dims, 8 mm slot coupon first"),
    ("Stability is engineering ", "— support polygon, ankle position, mass; not 'clover looks stable'"),
    ("Label what's unproven ", "— printable ≠ walking-ready"),
], size=16)
footer(s, 9)

# 10 ─ Case: circuit boards ---------------------------------------------------------------
s = new_slide("Circuit boards. Two flavours: enclosures that fit existing boards (Pimoroni Badgeware Tufty/Badger/Blinky 2350 — "
              "reference geometry checked for zero penetration across all three boards) and our own Gridfinity-sized PCB modules on "
              "a 6-wire DeckRail bus. The agent drafts KiCad files, BOMs, a browser preview, and the mechanical dock — including a "
              "datasheet-driven 0.90 mm working gap for Harwin spring contacts.")
title(s, "Case study · circuit boards", "Enclosures that fit boards — and boards that fit bins")
image(s, "cyberdeck-tufty.png", 0.6, 1.8, 4.1, 3.2)
caption(s, 0.6, 5.03, 4.1, "Cyberdeck armour for Pimoroni Badgeware boards.")
image(s, "fusetube-pcb.png", 4.9, 1.8, 3.2, 3.2)
caption(s, 4.9, 5.03, 3.2, "DeckRail fuse-tube module preview.")
image(s, "deckrail-assembly.png", 8.3, 1.8, 4.4, 3.2)
caption(s, 8.3, 5.03, 4.4, "Press-fit dock: assembly + exploded.")
bullets(s, 0.6, 5.5, 12.1, 1.5, [
    ("Fit-around-the-board: ", "reference meshes of 3 boards, zero penetration, open USB/display/button volumes"),
    ("Board-in-a-bin: ", "Gridfinity 42 mm grid, 6-net bus, KiCad + BOM + browser preview; contact gap from the datasheet"),
], size=15, gap=4)
footer(s, 10)

# 11 ─ Verification ----------------------------------------------------------------------
s = new_slide("This is the habit that made AI output trustworthy enough to print. The checks are cheap; the render is of the exact "
              "exported file, never a separate preview model. And we label anything not physically tested as unverified.")
title(s, "Trust, but verify", "No STL leaves without proof")
image(s, "bracket-inspection.png", 0.6, 1.8, 6.6, 4.75)
caption(s, 0.6, 6.58, 6.6, "scripts/render_inspection.py: six views of the exact exported STL.")
checks = [
    "One watertight solid, positive volume",
    "Extents match the brief (units stated)",
    "Clearance along the insertion direction",
    "Six-view render of the exact export",
    "Fit coupon printed before the full part",
    "Unverified = labelled unverified",
]
for i, c in enumerate(checks):
    y = 1.85 + i * 0.78
    box(s, 7.6, y, 5.1, 0.66, fill=PANEL)
    text(s, 7.75, y + 0.1, 0.5, 0.5, "✓", size=20, bold=True, color=TEAL)
    text(s, 8.25, y + 0.14, 4.4, 0.5, c, size=16)
footer(s, 11)

# 12 ─ Blender MCP ---------------------------------------------------------------------
s = new_slide("Blender MCP: an MCP server plus a Blender add-on that opens a local socket, so the agent can query the scene, create or "
              "modify objects, set materials and run Python inside the open Blender session. We use it for interactive look-dev and "
              "quick inspection. For anything we ship, we capture the steps into a headless script so the result is reproducible.")
title(s, "Blender MCP", "Letting the agent drive a live Blender session")
nodes = [("AI agent", "Claude / Hermes", AMBER), ("MCP server", "blender-mcp (uvx)", TEAL), ("Blender add-on", "socket in the open scene", TEAL), ("Blender", "objects · materials · renders", MUTED)]
for i, (h, d, c) in enumerate(nodes):
    x = 0.6 + i * 3.12
    box(s, x, 1.95, 2.6, 1.35, fill=PANEL, line=c)
    text(s, x, 2.08, 2.6, 0.5, h, size=19, bold=True, align=PP_ALIGN.CENTER)
    text(s, x, 2.6, 2.6, 0.5, d, size=13, color=MUTED, align=PP_ALIGN.CENTER)
    if i < 3:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.65), Inches(2.45), Inches(0.42), Inches(0.35))
        a.fill.solid(); a.fill.fore_color.rgb = c; a.line.fill.background()
box(s, 0.6, 3.65, 5.9, 3.1, fill=PANEL)
text(s, 0.85, 3.8, 5.4, 0.5, "Live, via MCP", size=19, bold=True, color=TEAL)
bullets(s, 0.85, 4.35, 5.5, 2.4, ["Inspect an imported STL: bounds, orientation", "Try materials & lighting for presentation renders",
                                  "“Rotate it so the slot faces the camera”", "Explore before committing to a script"], size=15, gap=4)
box(s, 6.8, 3.65, 5.9, 3.1, fill=PANEL)
text(s, 7.05, 3.8, 5.4, 0.5, "Headless, via script", size=19, bold=True, color=AMBER)
bullets(s, 7.05, 4.35, 5.5, 2.4, ["blender -b -P render_inspection.py -- part.stl out/", "Identical views across every revision",
                                  "Runs on any machine / CI, no GUI", "This is what ships with the STL"], size=15, gap=4, bcolor=AMBER)
footer(s, 12)

# 13 ─ Prompt patterns --------------------------------------------------------------
s = new_slide("Four prompt shapes that cover most of our work. Full versions with fill-in-the-blank fields are in prompts/ in the repo.")
title(s, "Prompt patterns", "Four prompts that cover most of our work")
prompts = [
    ("Photo → part", "“Here's a photo of a clock chime selector with a ruler. Overall length is 63 mm. Rebuild it as a parametric "
     "script, export one watertight STL, render six views, and list every dimension you estimated.”"),
    ("Revise an existing STL", "“Keep the original file untouched. Measure bounds, bodies and the servo holes first. Widen the "
     "sole to 70 mm but preserve the ankle interface exactly. Show v1 and v2 with the same views.”"),
    ("Enclosure for a board", "“Design screw-fastened armour for these three boards. Use their reference meshes. Prove zero "
     "penetration and open USB, display and button volumes. Include a fit gauge to print first.”"),
    ("PCB module", "“A 1×1 Gridfinity module on our 6-wire DeckRail bus: three LED tubes and a pot. KiCad files, BOM, a browser "
     "preview, and no I²C pull-ups on the module.”"),
]
for i, (h, q) in enumerate(prompts):
    x = 0.6 + (i % 2) * 6.15; y = 1.85 + (i // 2) * 2.5
    box(s, x, y, 5.95, 2.3, fill=PANEL)
    text(s, x + 0.25, y + 0.18, 5.4, 0.45, h, size=18, bold=True, color=AMBER)
    text(s, x + 0.25, y + 0.68, 5.5, 1.6, q, size=15, color=INK)
footer(s, 13)

# 14 ─ Try it ----------------------------------------------------------------------
s = new_slide("If time allows, run this live. Three commands: generate, check, render. Change --width and re-run to show the "
              "parametric point. Render takes ~25 s on our desktop.")
title(s, "Try it", "Three commands from idea to inspection sheet")
box(s, 0.6, 1.85, 6.4, 4.7, fill=RGBColor(0x0A, 0x0F, 0x1C), line=PANEL2)
cmd = [
    [("# 1  generate a parametric part", {"color": MUTED})],
    [("uv run --with manifold3d --with trimesh \\", {})],
    [("  scripts/examples/parametric_bracket.py \\", {})],
    [("  --width 30 --leg 40 --out bracket.stl", {"color": TEAL})],
    [(" ", {})],
    [("# 2  prove it's one printable solid", {"color": MUTED})],
    [("uv run --with trimesh \\", {})],
    [("  scripts/mesh_check.py bracket.stl", {})],
    [(" ", {})],
    [("# 3  render the exact export", {"color": MUTED})],
    [("blender -b -P scripts/render_inspection.py \\", {})],
    [("  -- bracket.stl out/", {"color": TEAL})],
]
text(s, 0.85, 2.05, 6.0, 4.4, cmd, size=14, font=MONO, spacing=1.05)
image(s, "bracket-inspection.png", 7.3, 1.85, 5.4, 3.6)
bullets(s, 7.3, 5.6, 5.4, 1.2, [("Result: ", "40 × 30 × 40 mm, one watertight body, six views"),
                                 ("Change a number, ", "re-run — that's the whole revision cycle")], size=14, gap=4)
footer(s, 14)

# 15 ─ Lessons & limits ------------------------------------------------------------
s = new_slide("Be honest about limits — it builds credibility. The agent is fast and tireless, but it will confidently guess a hidden "
              "dimension or an orientation. Skills are how we stop it repeating mistakes; the printer is still the final judge.")
title(s, "Lessons & limits", "What AI is great at — and where humans still matter")
box(s, 0.6, 1.85, 5.95, 4.85, fill=PANEL)
text(s, 0.85, 2.0, 5.5, 0.5, "AI is great at", size=20, bold=True, color=TEAL)
bullets(s, 0.85, 2.6, 5.5, 4.0, ["Turning a description into parametric code", "Tireless revisions & consistent renders",
                                 "Reading datasheets and product specs", "Writing the README, BOM and measurement guide",
                                 "Remembering lessons — once they're in a skill"], size=16)
box(s, 6.75, 1.85, 5.95, 4.85, fill=PANEL)
text(s, 7.0, 2.0, 5.5, 0.5, "Humans still own", size=20, bold=True, color=CORAL)
bullets(s, 7.0, 2.6, 5.5, 4.0, ["Measuring the real thing (and hidden depths)", "Tolerances for your printer & material",
                                "Mechanism behaviour: latches, loads, gait", "Saying “that's not what I meant” early",
                                "The physical test print"], size=16, bcolor=CORAL)
footer(s, 15)

# 16 ─ Repo ----------------------------------------------------------------------
s = new_slide("Everything is in the repo: the deck itself, sanitised copies of our real skills, the prompt library and the scripts "
              "from the demo. Please open a PR with your own skills or prompts — that's the point.")
title(s, "Take it with you", "Skills, prompts & scripts — in one repo")
box(s, 0.6, 1.85, 12.1, 0.9, fill=PANEL2)
text(s, 0.6, 1.95, 12.1, 0.7, REPO, size=26, bold=True, color=AMBER, font=MONO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tree = [
    ("skills/", "SKILL.md playbooks: printable parts, model regression, Gridfinity PCBs, inspection renders"),
    ("prompts/", "fill-in-the-blank prompts for each workflow"),
    ("scripts/", "mesh_check.py · render_inspection.py · examples/"),
    ("docs/", "workflow, Blender MCP setup, then vs now"),
    ("deck/", "this presentation + the script that builds it"),
]
box(s, 0.6, 3.0, 7.6, 3.7, fill=RGBColor(0x0A, 0x0F, 0x1C), line=PANEL2)
for i, (k, d) in enumerate(tree):
    y = 3.25 + i * 0.66
    text(s, 0.85, y, 1.6, 0.5, k, size=16, font=MONO, bold=True, color=TEAL)
    text(s, 2.45, y + 0.02, 5.6, 0.62, d, size=14, color=MUTED)
box(s, 8.45, 3.0, 4.25, 3.7, fill=PANEL)
text(s, 8.7, 3.15, 3.8, 0.5, "Contribute", size=20, bold=True, color=AMBER)
bullets(s, 8.7, 3.75, 3.85, 2.9, ["Add a skill from a lesson you paid for", "Share a prompt that worked first try",
                                  "Add a render of what you made", "Open a PR — templates included"], size=15, gap=6)
footer(s, 16)

# 17 ─ Thanks ----------------------------------------------------------------------
s = new_slide("Thank the audience; invite questions; point at the repo again.")
image(s, "cyberdeck-v2-sheet.png", 7.6, 0.6, 5.2, 6.3, frame=False)
text(s, 0.7, 2.0, 6.8, 1.4, "Thanks!", size=64, bold=True)
text(s, 0.7, 3.35, 6.6, 0.8, "Questions, ideas, parts you want to see built?", size=22, color=MUTED)
box(s, 0.7, 4.5, 0.08, 0.9, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)
text(s, 0.95, 4.45, 6.6, 1.0, [[("Skills · prompts · scripts", {"bold": True, "size": 18})], [(REPO, {"color": TEAL, "size": 13, "font": MONO})]])

prs.save(OUT)
print(f"wrote {OUT} with {len(prs.slides)} slides")
