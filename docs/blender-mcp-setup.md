# Blender MCP setup

[blender-mcp](https://github.com/ahujasid/blender-mcp) connects an MCP-capable agent to a running Blender through a small add-on that listens on a local socket.

1. Install [uv](https://docs.astral.sh/uv/).
2. In Blender: *Edit → Preferences → Add-ons → Install…* and pick `addon.py` from the blender-mcp repo. Enable it.
3. In the 3D viewport sidebar (N) open the **BlenderMCP** tab and click **Connect**.
4. Register the server with your agent, e.g. Claude Code:
   ```bash
   claude mcp add blender -- uvx blender-mcp
   ```
   or in a JSON MCP config:
   ```json
   { "mcpServers": { "blender": { "command": "uvx", "args": ["blender-mcp"] } } }
   ```
5. Ask the agent: "What's in the Blender scene?" to confirm.

Check the upstream README for the current install steps – they change between releases.

**Safety:** the add-on runs Python the agent sends inside Blender. Save your work and only connect agents you trust.

**Our rule:** explore live with MCP; ship with headless scripts (`blender -b -P …`) so results are reproducible.
