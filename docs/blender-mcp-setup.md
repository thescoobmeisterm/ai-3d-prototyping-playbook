# Blender MCP: future addition

**Status:** the add-on is installed and enabled in Blender, but the MCP server is not yet connected to any of our agents (Hermes, Claude Code, Codex). None of the example projects used it. Today every Blender step is an agent-written `bpy` script run with `blender -b -P`.

## What it is
[blender-mcp](https://github.com/ahujasid/blender-mcp) is an MCP server plus a Blender add-on that opens a local socket inside a running Blender. The agent can inspect the scene, create and modify objects, apply materials, run Python, and pull in assets.

## Benefits we expect
- **See the scene:** query objects, sizes and orientation without writing and re-running a script.
- **Faster look-dev:** materials, lighting and cameras for presentation renders, by conversation.
- **Human + agent in one scene:** nudge something by hand; the agent picks up from the current state.
- **Assets & image → 3D:** Poly Haven, Sketchfab and Poly Pizza assets, plus Hyper3D Rodin and Hunyuan3D generation, straight into the scene.
- **Mesh cleanup:** repair and scale generated models (e.g. the basketball chair) interactively.

## What won't change
Explore live, **ship from a script**. Anything we deliver is reproducible with a headless script and verified with `scripts/mesh_check.py`.

## Setup (for the experiment)
Follow the upstream README; steps change between releases. In outline:
1. Install [uv](https://docs.astral.sh/uv/).
2. Install and enable the add-on in Blender, then in the 3D viewport press `N` → **MCP for Blender** tab → **Start MCP Server**.
3. Register the server with your agent, e.g. `claude mcp add blender -- uvx blender-mcp`, or in JSON:
   ```json
   { "mcpServers": { "blender": { "command": "uvx", "args": ["blender-mcp"], "env": { "BLENDER_MCP_SAFE_MODE": "1" } } } }
   ```
4. Ask: "What's in the Blender scene?"

**Safety:** by default the agent can run any Python in Blender. Set `BLENDER_MCP_SAFE_MODE=1` and save your work first.
