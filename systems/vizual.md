# Vizual in this project

[Vizual](https://marketplace.visualstudio.com/items?itemName=asian-mario.vizual) is Rangga Gunarto’s VS Code extension. It draws **folders, files, and symbols** as a physics node graph. It does **not** import a custom diagram. It scans the workspace.

The maps in this folder are the opposite: they are the **game’s data flow**, authored by hand. Use both.

| Tool | What the nodes are | Open it |
|------|--------------------|---------|
| **This folder** | Systems (pickup, camera, HUD…) | [graph.html](graph.html), or mermaid in [pickup.md](pickup.md) |
| **Vizual** | Real C# files and classes | Command Palette → `Vizual: Open Project Graph` |

## Install

1. Extensions (`Ctrl+Shift+X`).
2. Search **Vizual** (publisher `asian-mario`).
3. Install. This workspace already recommends it in `.vscode/extensions.json`.

Or from the marketplace: `vscode:extension/asian-mario.vizual`.

## Graph the pickup code

1. `Ctrl+Shift+P` → **Vizual: Open Project Graph**.
2. **Change Root** → `Assets/Scripts`.
3. Click **Kitchen** to expand the pickup files.
4. Click **VrArmGuide.cs** to expand the class and methods.
5. **Ctrl+Click** a node to jump to the file.

Filters that keep Unity from drowning the graph (also in `.vscode/settings.json`):

- Include: `Assets/Scripts/**`
- Exclude: `**/Library/**`, `**/Temp/**`, `**/node_modules/**`, `**/.git/**`, `**/Build/**`
- Max nodes: raise it if Kitchen is clipped (default is a safety cap).

## What Vizual will not show

Edges in Vizual are **parent/child in the file tree**, not “this script calls that one.”

`VrArmGuide` → `TryGrab` → `PropHome.Grabbed` is a **call**, not a folder. That wiring is [graph.html](graph.html) and the mermaid in [pickup.md](pickup.md).

If you only want pickup files in Vizual, Change Root to `Assets/Scripts/Kitchen`, then Ctrl+Click `VrArmGuide.cs` from the editor separately — it lives one folder up.
