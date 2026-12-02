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


def footer(s, n=None):
    n = len(prs.slides)
    text(s, 0.6, 7.05, 8, 0.3, "AI × 3D Prototyping  ·  design.ai", size=10, color=MUTED)
    text(s, 11.7, 7.05, 1.1, 0.3, str(n), size=10, color=MUTED, align=PP_ALIGN.RIGHT)


def media(s, name, x, y, w, h, label="Add image"):
    """Image if deck/assets/<name> exists, else a dashed drop-zone placeholder."""
    if (A / name).exists():
        return image(s, name, x, y, w, h)
    ph = box(s, x, y, w, h, fill=PANEL, line=AMBER)
    ph.line.dash_style = 4  # dash
    text(s, x, y, w, h, [[(label, {"bold": True, "color": AMBER})], [(f"drop deck/assets/{name} and rebuild", {"size": 11, "color": MUTED, "font": MONO})]],
         size=16, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    return ph


# 1 ─ Title ------------------------------------------------------------------
s = new_slide("Open with the punchline: we stopped dragging primitives around and started describing parts, "
              "letting an agent write the geometry as code, and making it prove the result before we print. "
              "Everything in this talk — skills, prompts, scripts — is in the repo on the last slide.")
image(s, "cyberdeck-tufty.png", 7.2, 0.0, 6.13, 7.5, frame=False)
box(s, 0, 0, 7.6, 7.5, fill=BG, shape=MSO_SHAPE.RECTANGLE)
text(s, 0.7, 1.2, 6.6, 0.4, "DESIGN.AI  ·  TALK", size=14, color=AMBER, bold=True)
text(s, 0.7, 1.7, 6.8, 2.4, [[("From clicks", {})], [("to prompts", {"color": TEAL})]], size=58, bold=True, spacing=0.95)
text(s, 0.7, 3.75, 6.5, 1.4, "How we use AI agents, reusable skills, Blender and Python scripts to prototype "
     "3D parts for circuit boards, robots, clocks and more.", size=19, color=MUTED)
box(s, 0.7, 5.45, 0.08, 0.9, fill=AMBER, shape=MSO_SHAPE.RECTANGLE)
text(s, 0.95, 5.4, 6.6, 1.0, [[("DVGPro", {"bold": True, "size": 18})], [(REPO, {"color": MUTED, "size": 13, "font": MONO})]])

# 2 ─ What we've made ---------------------------------------------------------
s = new_slide("Quick tour of real outputs. Every one of these started as a sentence, a photo or a product page — "
              "not a CAD session. Each was delivered as STL + the script that made it + an inspection sheet.")
title(s, "Example projects", "Six real projects, made by describing them")
tiles = [
    ("clock-six-views.png", "Clock part", "from photos"),
    ("inmoov-leg-joints.png", "InMoov legs", "joint & foot mods"),
    ("cyberdeck-tufty.png", "Badgeware Cyberdeck", "armour design"),
    ("growbot-saddle-v2.png", "GrowBot saddle", "robot accessory"),
    ("basketball-chair.png", "Basketball chair", "image → 3D"),
    ("deckrail-r4-assembly.png", "Cartridges & rails", "circuit modules"),
]
tw, th = 3.85, 2.0
for i, (img, name, sub) in enumerate(tiles):
    x = 0.6 + (i % 3) * (tw + 0.3); y = 1.85 + (i // 3) * (th + 0.6)
    media(s, img, x, y, tw, th, "Basketball chair renders")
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
    ("5", "Render", "Headless Blender renders a six-view sheet of the exact STL.", TEAL),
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
s = new_slide("The stack. Nothing exotic: an agent, markdown skills, Blender driven by agent-written scripts, "
              "and a handful of Python geometry libraries. KiCad for boards. Our slicer and printer at the end.")
title(s, "The toolkit", "Small, boring, composable tools")
cards = [
    ("AI agent", "Hermes, Claude Code, Codex. Reads the brief, loads skills, writes & runs code.", AMBER),
    ("Skills", "SKILL.md playbooks: procedure + pitfalls + checks. Version-controlled know-how.", AMBER),
    ("Blender, scripted", "Agent writes bpy scripts; blender -b -P runs them headless: joints, renders, sheets.", TEAL),
    ("Vision checks", "The model reads reference photos and reviews every render before a human does.", TEAL),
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

# 6b ─ Models --------------------------------------------------------------------
s = new_slide("Which models, by job. 'What we used' comes from our session logs: the clock part started on Claude Fable 5.2 and rev 2 "
              "ran on GPT-6.2 Astra; Cyberdeck and InMoov ran on GPT-6.2 Sol; DeckRail and its latch-rework subagent ran on GPT-6.1 Sol; "
              "GrowBot v2 was built by Codex on a GPT-6 model; this deck was built with Claude Opus 5.5. These are our picks, not benchmarks, "
              "and model names change monthly. The skills and the checks matter more than the model.")
title(s, "Choosing models", "Which AI models to use, by job")
hdr_y = 1.75
box(s, 0.6, hdr_y, 12.1, 0.5, fill=PANEL2)
for x, w, t in [(0.8, 2.9, "JOB"), (3.8, 3.7, "WHAT WE USED"), (7.6, 5.0, "RECOMMENDATION")]:
    text(s, x, hdr_y + 0.1, w, 0.35, t, size=12, bold=True, color=AMBER)
rows = [
    ("Brief, design & review", "Claude Opus 5.5 · Claude Fable 5.2", "Frontier reasoning model with strong vision and writing. Turns a vague ask into a brief; judges 'does it look right'."),
    ("Parametric CAD code", "GPT-6.2 Sol / Astra (Codex, Hermes)", "Agentic coding model that runs long tool loops: writes the generator, runs checks and fixes failures."),
    ("Bounded subtasks", "GPT-6.1 Sol subagents", "Faster or cheaper model with a tight spec: measurement sheets, one verifier fix. Parent reviews."),
    ("Vision checks", "Same multimodal agent, every project", "Any multimodal model: read the photo, then review renders of the exported file."),
    ("Image → 3D", "Basketball chair: image-to-3D generator", "Dedicated generator for organic forms. Treat output as a concept mesh, then verify like any part."),
    ("Local / free models", "Not used for geometry yet", "Fine for READMEs and summaries. Test on a known part before trusting with CAD."),
]
for i, (job, used, rec) in enumerate(rows):
    y = 2.32 + i * 0.7
    box(s, 0.6, y, 12.1, 0.64, fill=PANEL if i % 2 == 0 else BG)
    text(s, 0.8, y + 0.13, 2.9, 0.5, job, size=15, bold=True)
    text(s, 3.8, y + 0.15, 3.7, 0.5, used, size=13, color=TEAL)
    text(s, 7.6, y + 0.04, 5.0, 0.6, rec, size=12, color=MUTED)
text(s, 0.6, 6.56, 12.1, 0.35, "Pick by job, not brand. The skill and the checks carry more weight than the model.", size=13, bold=True, color=AMBER, align=PP_ALIGN.CENTER)
footer(s)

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

# ── Example project slides ──────────────────────────────────────────────────

def project(kicker, heading, notes):
    s = new_slide(notes)
    title(s, kicker, heading)
    return s


def facts(s, x, y, w, items, size=15, h=None):
    """Small labelled fact rows: [(label, value), ...]"""
    for i, (k, v) in enumerate(items):
        yy = y + i * 0.62
        box(s, x, yy, w, 0.54, fill=PANEL)
        text(s, x + 0.18, yy + 0.09, 1.75, 0.4, k, size=12, bold=True, color=AMBER)
        text(s, x + 1.95, yy + 0.08, w - 2.05, 0.45, v, size=size - 2)


# P1 clock --------------------------------------------------------------------
s = project("Example 1 · clock part", "Reproducing a clock part from photos",
    "A chime-selector cam from a clock movement; no drawing exists. Photos plus one caliper measurement (63 mm overall). "
    "The agent digitised the outline from the most overhead photo, scaled from that one length, swept the cam ramps and built it "
    "in about 40 lines of Python with manifold3d. Rev 2 happened because the end view showed the mount was a side-entry slot, not "
    "a blind pocket. The agent also produced a measurement guide so the owner could confirm checkpoints with calipers.")
image(s, "clock-six-views.png", 0.6, 1.8, 5.4, 4.85)
image(s, "clock-measure-outline.png", 6.25, 1.8, 6.45, 2.1)
caption(s, 6.25, 3.93, 6.45, "Generated measurement guide: checkpoints to confirm with calipers.")
facts(s, 6.25, 4.4, 6.45, [
    ("Input", "Photos + one measured length (63 mm)"),
    ("Method", "Outline traced → scaled → cams swept, ~40 lines"),
    ("Rev 2", "End view showed a side-entry slot, not a pocket"),
    ("Output", "STL · script · six views · measurement sheet"),
])
footer(s)

# P2 InMoov ------------------------------------------------------------------
s = project("Example 2 · robotics", "InMoov Petit legs: modifying existing parts",
    "Starting from the published InMoov Petit STLs. Leg joints: the agent kept the original lower-arm (28.17 mm) and upper-arm "
    "(19.28 mm) tops at source scale, fused them into a 42×42 mm bridge, and made an aligned and a 90°-twisted version; both are "
    "single solids with zero non-manifold edges. Feet: v1 then v2 (open the toe bracket, thinner 5 mm sole) keeping the original "
    "pivot ears. Same render script for both, so revisions compare like-for-like. Not yet walk-tested.")
image(s, "inmoov-joint-source.png", 0.6, 1.8, 4.0, 2.75)
caption(s, 0.6, 4.58, 4.0, "1 · Inspect the untouched source joint")
image(s, "inmoov-leg-joints.png", 4.75, 1.8, 4.0, 2.75)
caption(s, 4.75, 4.58, 4.0, "2 · Aligned vs 90°-twisted joint")
image(s, "inmoov-foot-v1.png", 8.9, 1.8, 1.95, 2.75)
image(s, "inmoov-foot-v2.png", 10.75, 1.8, 1.95, 2.75)
caption(s, 8.9, 4.58, 3.8, "3 · Foot v1 → v2")
bullets(s, 0.6, 5.05, 12.1, 1.9, [
    ("Source files stay read-only: ", "measure bounds, bodies and pivot holes before touching anything"),
    ("Keep the interfaces: ", "servo-hole spacing and pivot ears untouched; only the contour or rotation changes"),
    ("Label the limits: ", "a printable mesh isn't a walking robot. Gait, load and servo torque get tested separately"),
], size=15, gap=4)
footer(s)

# P3 Cyberdeck -----------------------------------------------------------------
s = project("Example 3 · enclosure design", "Badgeware Cyberdeck: armour for three boards",
    "Screw-fastened replacement armour for the Pimoroni Badgeware Tufty, Badger and Blinky 2350, styled after a rugged concept image. "
    "V1 was a fit-development frame with one universal front; V2 adds device-specific fronts, captive button caps, a shared rear tray, "
    "yellow armour plates and engraved lettering. Verification: 344,930 reference-surface samples across all three boards with zero "
    "penetration, plus exact booleans. The concept's nine fictional buttons were replaced by the real five, and the USB port moved to the real side.")
image(s, "cyberdeck-v1.png", 0.6, 1.8, 3.6, 3.3)
caption(s, 0.6, 5.13, 3.6, "V1: fit-development frame")
image(s, "cyberdeck-tufty.png", 4.35, 1.8, 4.3, 3.3)
caption(s, 4.35, 5.13, 4.3, "V2: Tufty installed")
image(s, "cyberdeck-rear.png", 8.8, 1.8, 3.9, 3.3)
caption(s, 8.8, 5.13, 3.9, "V2: shared rear tray")
bullets(s, 0.6, 5.6, 12.1, 1.4, [
    ("Concept → real constraints: ", "the 9 buttons in the art became the board's real 5; USB-C on the side where it actually is"),
    ("Proved, not eyeballed: ", "344,930 surface samples, zero penetration across all 3 boards; ports and buttons kept open"),
], size=15, gap=4)
footer(s)

# P4 GrowBot --------------------------------------------------------------------
s = project("Example 4 · robot accessory", "GrowBot saddle: from blob to Western saddle",
    "A phone mount that makes our robot vacuum look like it's wearing a saddle. The agent identified the exact case from a screenshot "
    "and used manufacturer dimensions. v1 fitted fine but looked like a blob. The brief was rewritten (pommel, cantle, skirts, horn) and "
    "v2 was regenerated parametrically: 122 × 75.4 × 57.5 mm, one solid. A short slot coupon is printed first. Adhesion and stability "
    "while the robot moves are not tested yet.")
image(s, "growbot-saddle-v1.png", 0.6, 1.8, 2.9, 3.35)
caption(s, 0.6, 5.18, 2.9, "v1: fits, but it's a blob")
image(s, "growbot-saddle-v2-phone.png", 3.65, 1.8, 4.6, 3.35)
caption(s, 3.65, 5.18, 4.6, "v2: horn, pommel, cantle, skirts")
facts(s, 8.45, 1.8, 4.25, [
    ("Input", "Screenshot of the phone case"),
    ("Dims", "Manufacturer spec, not packaging"),
    ("Fit", "8 mm slot coupon printed first"),
    ("v2", "122 × 75.4 × 57.5 mm, one solid"),
    ("Mount", "Flat base, removable foam tape"),
], size=14)
bullets(s, 0.6, 5.7, 12.1, 1.2, [
    ("Lesson: ", "visual fidelity is its own acceptance test. Write the look (horn, cantle, skirts) into the brief, not just the fit"),
], size=15)
footer(s)

# P5 Basketball chair ---------------------------------------------------------
s = project("Example 5 · image → 3D", "Basketball chair: from a picture to a model",
    "TODO: fill in the tool used for image-to-3D generation and the actual steps/numbers. Add renders as "
    "deck/assets/basketball-chair.png (and basketball-chair-source.png for the input image), then rebuild the deck.")
media(s, "basketball-chair-source.png", 0.6, 1.8, 3.9, 4.0, "Source image")
arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(4.65), Inches(3.55), Inches(0.5), Inches(0.5))
arr.fill.solid(); arr.fill.fore_color.rgb = AMBER; arr.line.fill.background()
media(s, "basketball-chair.png", 5.3, 1.8, 4.2, 4.0, "Generated chair")
bullets(s, 9.75, 1.85, 3.0, 4.2, [
    ("Image → mesh ", "with an image-to-3D model"),
    ("Clean up: ", "repair, scale to real size"),
    ("Verify: ", "watertight, one body"),
    ("Render ", "the exact export"),
], size=15)
caption(s, 0.6, 5.9, 12.1, "Concept-first workflow: generate the form from a picture, then make it physically real with the same checks.", size=14)
footer(s)

# P6 Cartridges & rails ----------------------------------------------------------
s = project("Example 6 · circuit hardware", "Cyberdeck circuit cartridges & rails",
    "DeckRail: Gridfinity-sized circuit cartridges on a 6-wire bus (GND, 5V, SDA, SCL, INT, SPARE). V1 was screw-mounted bench carriers "
    "in five lengths (1×1 to 1×5) from one generator. The requirement then changed: cartridges must press straight onto the rail front "
    "without disturbing neighbours. R4 uses Harwin S7221-45R spring contacts (0.90 mm working height from the datasheet) and four "
    "independent catches, and passes all 215 mesh checks. The fuse-tube module has KiCad files, a BOM and a browser preview. Physical "
    "fit and power tests are still pending.")
image(s, "deckrail-carriers.png", 0.6, 1.8, 3.6, 3.15)
caption(s, 0.6, 4.98, 3.6, "V1: screw carriers, 1×1 to 1×5")
image(s, "deckrail-r4-assembly.png", 4.35, 1.8, 4.6, 3.15)
caption(s, 4.35, 4.98, 4.6, "R4: press-fit cartridge, neighbours stay in")
image(s, "fusetube-pcb.png", 9.1, 1.8, 3.6, 3.15)
caption(s, 9.1, 4.98, 3.6, "Fuse-tube module: browser preview")
bullets(s, 0.6, 5.45, 12.1, 1.5, [
    ("One bus, one grid: ", "42 mm Gridfinity cells, 6 contacts per cell, no I²C pull-ups on modules"),
    ("Datasheet-driven: ", "contact gap 0.90 mm (min 0.63 mm) from Harwin S7221-45R; four independent catches; 215 mesh checks pass"),
    ("Board + bin together: ", "KiCad, BOM, PCBWay settings and a browser preview, generated alongside the mechanics"),
], size=14, gap=3)
footer(s)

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

# 12 ─ Blender today + Blender MCP (future) ----------------------------------------
s = new_slide("Honest status: every Blender step in these projects was a Python script the agent wrote and ran headless "
              "(InMoov joints via build_joints.py, the foot renders, the inspection sheets). Blender MCP is installed (the add-on is "
              "enabled and the repo is cloned) but it isn't connected to any of our agents yet, so it hasn't been used on a project. "
              "That's the next experiment. The biggest wins we expect: conversational look-dev for presentation renders, a live scene "
              "the agent and a human can both edit, and cleanup of image-to-3D meshes like the basketball chair. Rule we'll keep: explore "
              "live, ship from a script.")
title(s, "Blender: today & next", "Scripts today, Blender MCP next")
box(s, 0.6, 1.8, 5.2, 4.95, fill=PANEL, line=TEAL)
text(s, 0.85, 2.0, 4.8, 0.5, "TODAY · in every project", size=13, bold=True, color=TEAL)
text(s, 0.85, 2.35, 4.8, 0.6, "Agent-written Blender scripts", size=21, bold=True)
bullets(s, 0.85, 3.05, 4.8, 2.4, [
    ("bpy scripts ", "build, fuse and rotate parts (InMoov joints)"),
    ("Headless renders ", "with the same cameras every revision"),
    ("Runs anywhere, ", "no GUI; the script ships with the STL"),
], size=15, gap=6)
box(s, 0.85, 5.55, 4.7, 0.95, fill=RGBColor(0x0A, 0x0F, 0x1C))
text(s, 1.0, 5.62, 4.5, 0.85, [[("blender -b -P render_inspection.py \\", {})], [("  -- part.stl out/", {"color": TEAL})]], size=13, font=MONO)

box(s, 6.05, 1.8, 6.65, 4.95, fill=PANEL, line=AMBER)
text(s, 6.3, 2.0, 4.0, 0.5, "FUTURE ADDITION", size=13, bold=True, color=AMBER)
chip = box(s, 9.55, 1.95, 2.95, 0.42, fill=PANEL2)
text(s, 9.55, 1.95, 2.95, 0.42, "installed · not wired up yet", size=11, color=MUTED, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 6.3, 2.35, 6.2, 0.6, "Blender MCP: talk to a live scene", size=21, bold=True)
benefits = [
    ("See the scene: ", "agent queries objects, sizes and orientation without re-running scripts"),
    ("Faster look-dev: ", "materials, lighting and cameras for presentation renders, by conversation"),
    ("Human + agent, one scene: ", "nudge by hand, the agent picks up from the current state"),
    ("Assets & image→3D: ", "Poly Haven, Sketchfab, Hyper3D Rodin and Hunyuan3D, straight into the scene"),
    ("Mesh cleanup: ", "repair and scale generated models (like the chair) interactively"),
]
bullets(s, 6.3, 3.05, 6.25, 3.0, benefits, size=14, gap=5, bcolor=AMBER)
text(s, 6.3, 6.15, 6.25, 0.5, [[("Rule we'll keep: ", {"bold": True, "color": AMBER}), ("explore live, ship from a script. Safe mode on.", {"color": MUTED})]], size=13)
footer(s)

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
    ("docs/", "workflow, model picks, Blender MCP (future)"),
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

# Keep the editable presenter guide and the embedded notes in sync.
import re
from unicodedata import normalize


def compact(text):
    return ' '.join(normalize('NFC', text).split())


notes_source = (HERE / 'speaker-notes.md').read_text(encoding='utf-8')
notes_sections = re.split(r'^## (.+)$', notes_source, flags=re.MULTILINE)
notes = list(zip(notes_sections[1::2], notes_sections[2::2]))
if len(notes) != len(prs.slides):
    raise ValueError(f'Expected {len(prs.slides)} speaker-note sections, got {len(notes)}')
for slide, (heading, body) in zip(prs.slides, notes):
    slide_texts = {compact(shape.text) for shape in slide.shapes if shape.has_text_frame}
    if compact(heading) not in slide_texts:
        raise ValueError(f'Speaker notes are out of sync at {heading!r}')
    body = re.sub(r'\*\*(.*?)\*\*', r'\1', body.strip())
    slide.notes_slide.notes_text_frame.text = body

prs.save(OUT)
print(f"wrote {OUT} with {len(prs.slides)} slides")
