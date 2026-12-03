# Design.ai speaker notes

## From clicks to prompts
**Talking points**
- Open on the Cyberdeck: “The AI didn’t hand us this enclosure. It wrote the geometry, ran the checks, and gave us something we could revise.”
- The difference is not manual versus automatic. It’s whether you can explain, rebuild, and check the part after the first version.
**Likely question: Is this prompt-to-STL in one shot?**
No. The prompt starts a loop. The useful result is an editable generator, an exported part, and evidence that says what passed and what still needs a real-world test.

## Six real projects, made by describing them
**Talking points**
- Group the examples by what we started with: photos for the clock, existing meshes for InMoov, reference geometry for the Cyberdeck, and a mechanical interface for the rails.
- The saddle shows the difference between getting something to fit on paper and getting it to look right. The chair follows a separate route: generated image, generated mesh, slicer coloring, and a photographed physical print.
**Likely question: Are these all printed and field-tested?**
No. Most of what’s shown is prototype evidence. A render, a passing mesh check, a successful print, and a part that works in service are four different claims.

## Modeling by hand in Tinkercad & Blender
**Talking points**
- These are my Tinkercad screenshots of a similar clock part I modeled by hand a few years ago, not the chime selector from the later case study. On the left, point out the individual solids and translucent hole shapes. On the right, show the resulting grouped model.
- Manual tools still make sense for a quick sketch. Our pain point was replaying a sequence of changes and explaining which dimensions mattered.
**Likely question: Can’t regular CAD already do parametric modeling?**
Yes. This is not a claim that AI invented parametric CAD. The change is that an agent can draft and run the generator from a brief, and we can review it alongside the checks.

## Describe → script → verify → render → print
**Talking points**
- Start with units, dimensions and their sources, the mating part, assembly direction, and what must not change.
- Ask for named parameters, a fresh STL, a verifier that reloads it, and render views that expose the critical features. Test the smallest usable interface first.
**Likely question: What if a dimension is missing?**
Ask for it if it controls fit or function. Otherwise label the estimate and keep it adjustable. A photo can guide shape; it cannot establish hidden depths or tolerances.

## What actually changed
**Talking points**
- Use the “change a size” row: change the parameter, rebuild, compare with the previous export, and rerun the same checks.
- Preserve the original inputs. Save the generator, parameter values, and evidence together so the next person can see what changed.
**Likely question: How much time does it save?**
We don’t have a controlled timing comparison. The clearest benefit is repeatability: changing a parameter and rerunning a check is easier than reconstructing the original sequence of edits.

## Small, boring, composable tools
**Talking points**
- Distinguish the agent (which reads instructions and runs tools), the model (which proposes and reasons), and the geometry tools (which actually create or check the part).
- Use Python geometry libraries for measured solids and Blender scripts for selected geometry operations and inspection renders. Use native EDA tools for PCB sign-off.
**Likely question: What’s the minimum setup?**
For the clock-part demo: Python through uv, the repo scripts, and Blender for renders. You can run the demo without any AI account or Blender MCP.

## Which AI models to use, by job
**Talking points**
- Pick for the bottleneck: image understanding for photos and shape review; reliable tool use for writing, running, and debugging the generator; a smaller model for narrow, reviewable tasks.
- The model names are examples from our work, not a ranking. Codex and Hermes are agent environments, not model names. The chair used ChatGPT Image for the concept and Hyper3D Rodin for the mesh.
**Likely question: How would I compare two models?**
Give both the same measured part, untouched reference files, and pass/fail criteria. Compare the exported geometry, assumption reporting, whether the checks actually ran, and how much correction each needed.

## Every failed print becomes a rule
**Talking points**
- A prompt gives this part’s brief; a skill carries reusable procedure and failure checks; a script executes the procedure.
- Use a concrete lesson: “Check the part from the insertion direction” is more reusable than “Fix the slot on this clock part.” A review catch can become a rule even if nothing was printed.
**Likely question: Can a skill guarantee the model follows it?**
No. It tells the agent what to do. The verifier and the human review tell you whether it happened.

## Reproducing a clock part from photos
**Talking points**
- Trace the visible outline, use the sticky-note photo to estimate about 63 mm overall, then script the cam profiles. Use the measurement guide to confirm the dimensions that the photos couldn’t establish.
- The owner spotted the missing side-entry slot. The final photo compares the original at the back with the printed replica in front. The owner reported the size was a little big; the photo alone doesn’t establish fit or identify the printed revision.
**Likely question: Could you reproduce it accurately from one photo?**
Not reliably. Perspective and hidden features can fool you. Use multiple views, a real measurement to set scale, and caliper readings for the mating features before claiming fit.

## InMoov Petit legs: modifying existing parts
**Talking points**
- Start with the InMoov Petit photo from Printables for context. Then show the source joint and the two foot designs: V2 opens the toe side and reduces the sole from 8 mm to 5 mm while keeping the pivot holes in place. The foot hasn’t been printed yet.
- Compare versions with the same camera, then check the features numerically. A picture alone won’t show a small pivot shift.
**Likely question: Does passing the mesh checks mean it will walk?**
No. Check servo fit and joint travel on the physical assembly before load or gait trials. Mesh checks don’t establish strength, torque margin, or stability.

## Badgeware Cyberdeck: armour for three boards
**Talking points**
- Use the concept for the look; use the board models for the dimensions. Point to the real USB location and the move from a common fit frame to device-specific fronts.
- Show the first competition enclosure print. The digital overlap checks passed against the board references, but the photo doesn’t establish board fit or button travel.
**Likely question: How did you check button clearance?**
Check the cap against the modeled switch location and test its travel envelope in CAD. On the assembled print, test that every button presses, registers, and springs back without sticking.

## GrowBot saddle: from blob to Western saddle
**Talking points**
- Separate the mechanical brief (phone case, slot, flat base) from the visual brief (horn, pommel, cantle, skirts). Show what changed in the brief, then point to those features in the render.
- Use the case spec for the starting envelope and a slot coupon for the actual bottom thickness and fit. The final panel shows the printed saddle holding GrowBot on the moving vacuum. The short clip loops in PowerPoint Slide Show; the PDF uses a still. This demonstration does not establish long-term adhesion or stability.
**Likely question: Why not trust the manufacturer’s case dimensions?**
The published thickness can be a maximum across the whole case. The coupon tests the local section that goes into the slot. Once it fits, test adhesion and stability separately.

## Basketball chair: from prompt to print
**Talking points**
- The original ChatGPT prompt mapped one hoop feature to each chair feature: the net became the legs, the rim the seat, and the backboard the back. Show how that silhouette carries through to the Rodin mesh.
- The concept image went directly into Hyper3D’s Rodin workspace. Then the maker assigned colors in Anycubic Slicer and printed it. The last two images are photos of the actual print, not slicer screenshots. The plush photo shows its scale and use.
**Likely question: Did Rodin also do the coloring or did this use Blender MCP?**
No. Rodin made the geometry from the ChatGPT image. The maker assigned the print colors in Anycubic Slicer. This project did not use Blender MCP; it produced a miniature, not load-bearing furniture.

## Cyberdeck circuit cartridges & rails
**Talking points**
- Explain the three separate jobs: mechanical docking and release, spring contact alignment, and electrical connectivity. Point to what changed between screw carriers and the R4 press-fit prototype.
- Point to the actual test prints: a two-position rail on the left and a separate single-position prototype on the right. The photo documents physical prototypes, not a confirmed revision, fit result, or working circuit.
- The mesh checks test the modeled geometry. The fuse-tube browser preview is a separate design aid, not evidence of a working assembled circuit.
**Likely question: Is it ready to fabricate or power up?**
No. Review the boards in KiCad, verify DRC and fabrication outputs, then test unpowered continuity and isolation on a physical sample. Verify latch material behavior and contact reliability before treating it as a working system.

## DeckRail: the two boards behind the dock
**Talking points**
- On the rail side, six spring contacts are meant to meet six flat pads on the cartridge side. These are views of the copper geometry from the actual board files; they do not show installed components.
- The cartridge view is from underneath, so the order looks reversed on screen. The electrical pin assignments haven’t changed. These boards were designed for unpowered contact testing.
**Likely question: Did KiCad validate these boards for fabrication?**
No. The images were rendered from the native KiCad layout data for inspection, not produced as fabrication plots. Native KiCad DRC, fabrication review, and physical continuity and isolation tests are still separate steps.

## No STL leaves without proof
**Talking points**
- Point to the InMoov Petit foot V2 inspection sheet. The U-shaped toe opening and pivot holes are visible from different angles.
- Reopen the STL from disk. Check bounds, positive volume, watertightness, and the expected number of bodies. Render that exact file with fixed camera views.
- Then check the specific interface: gap, insertion path, access, or retained features. Use the slicer and a coupon for the physical process.
**Likely question: What does watertight mean, and what doesn’t it prove?**
It means the mesh is closed. It does not prove correct millimeter scale, printability on a given machine, strength, or a good fit. Check those separately.

## Scripts today, Blender MCP next
**Talking points**
- The documented Blender work used Python scripts run headless. Blender MCP was not used on these examples.
- A future live connection could help inspect the current scene and iterate on camera, material, and lighting choices. Keep a script as the reproducible record of anything delivered.
**Likely question: Do I need MCP to follow the talk or run the demo?**
No. MCP is optional and future-facing here. The demo uses the command-line Blender executable and the repo script.

## Four prompts that cover most of our work
**Talking points**
- Try this prompt structure: “Here’s what I have, here’s what must change, here’s what must stay fixed, and here’s how we’ll check.”
- Ask for the generator, export, assumptions and checks. For revisions, name the exact interface to preserve instead of saying “make it fit better.”
**Likely question: What if the first result looks wrong?**
Show the view where the mismatch is visible. Name the feature and ask for a narrow revision with a before/after comparison. If it’s a dimension problem, measure it rather than arguing from the render.

## Three commands from idea to inspection sheet
**Talking points**
- Run the slide commands from the repo root: regenerate the clock selector, check the exported STL, and render it.
- Change the 63 mm input and compare the new extents. Preserve the first export before rerunning: the generator writes to the same filename. Keep the pre-rendered sheet handy for the live demo.
**Likely question: Do I need to understand all the Python?**
Start with the CLI parameters and the JSON check report. For real parts, have someone review the generator and the critical checks; don’t rely on a green report you can’t explain.

## What AI is great at — and where humans still matter
**Talking points**
- The agent is useful for generating alternatives, writing scripts, and repeating checks. The owner supplies intent, confirms dimensions, and signs off on the part.
- When things go wrong, distinguish a bad input, a bad model, and a print/process issue. Each needs a different fix.
**Likely question: What prevents an agent from checking the wrong thing?**
Use checks tied to the real interface and the exported file. Review the check itself, not just its result. For critical parts, use independent review and physical tests.

## Skills, prompts & scripts — in one repo
**Talking points**
- Start with the bracket, then pick a prompt template and pair it with the relevant skill. The deck source and these notes are versioned alongside them.
- The repo is public. The next slide has a QR code that opens the GitHub repository without a sign-in.
**Likely question: What’s the most helpful contribution?**
A real failure mode with a small example: the prompt, a sanitized input, what broke, and one rule or check that would have caught it.

## Questions, ideas, parts you want to see built?
**Talking points**
- Leave this slide up during Q&A so people can scan the QR code for the deck, skills, prompts, and scripts.
- Close with a practical first project: a bracket with one measured interface, one tunable dimension, and one test you can run cheaply.
- If someone brings a part idea, ask what it mates with and what would count as success before talking about tools.
**Likely question: What should I take away if I only remember one thing?**
Use AI to produce something you can rerun and check. Keep the generator, inspect the exported part, and measure the real fit before calling it done.
