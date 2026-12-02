# Which AI models to use

Our picks by job. "What we used" comes from our session logs. These are not benchmarks, and model names change often.

| Job | What we used | Recommendation |
|---|---|---|
| Brief, design & review | Claude Opus 5.5, Claude Fable 5.2 | Frontier reasoning model with strong vision and writing. Turns a vague ask into a brief; judges "does it look right". |
| Parametric CAD code | GPT-6.2 Sol / Astra (via Codex and Hermes) | Agentic coding model that runs long tool loops: writes the generator, runs checks, fixes failures. |
| Bounded subtasks | GPT-6.1 Sol subagents | Faster or cheaper model with a tight spec (a measurement sheet, one verifier fix). The parent reviews the result. |
| Vision checks | The same multimodal agent, every project | Any multimodal model. Read the reference photo, then review renders of the exported file. |
| Image → 3D | Basketball chair: ChatGPT Image → [Hyper3D Rodin](https://hyper3d.ai/workspace/rodin) | Dedicated generator for organic forms. Treat output as a concept mesh, then verify like any part. |
| Local / free models | Not used for geometry yet | Fine for READMEs and summaries. Test on a known part before trusting with CAD. |

## By project
- **Clock part:** Claude Fable 5.2 (first model), GPT-6.2 Astra (rev 2), GPT-6.1 Sol subagent (measurement guide)
- **Badgeware Cyberdeck:** GPT-6.2 Sol
- **InMoov legs:** GPT-6.2 Sol
- **GrowBot saddle v2:** Codex (GPT-6-based agent)
- **DeckRail cartridges & rails:** GPT-6.1 Sol (parent and latch-rework subagent)
- **Basketball chair:** ChatGPT Image for the concept, Rodin 3D for the mesh, and Anycubic Slicer for print colors. Exact image and mesh model versions were not recorded.
- **This deck & repo:** Claude Opus 5.5

**Rule:** pick by job, not brand. The skill and the checks carry more weight than the model.
