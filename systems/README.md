# Nanachef systems

You stand behind Nanachi in her hideout and help her cook. These notes map how that actually works — in plain words, with technical diagrams.

**Start here if you want the picture.** Open the interactive graph in the editor, then read the pickup chapter.

| | Open this | What you get |
|---|---|---|
| **System Design Visualizer** | [system_design_visualizer.html](system_design_visualizer.html) | Interactive system visualizer with live simulators for Camera, Inputs, Locomotion, Kitchen, Smoke, and Rosetta Stone. |
| **Interactive graph** | [graph.html](graph.html) | Clickable node map. Data hops along the edges. Same engine Vizual uses (`vis-network`). |
| **Whole game** | [nanachef.md](nanachef.md) | Every big piece of the game, and who talks to whom. |
| **Pickup (this chapter)** | [pickup.md](pickup.md) | How she takes a thing, holds it, and puts it back. |
| **Module redesign** | [nanachef-architecture-visualizer.html](nanachef-architecture-visualizer.html) | How Camera, Input, Walk, Hands, and HUD would change. Same boxes, arrows in are what move. Keys `1` `2` `3`. |
| **Shared flags, before / after** | [contracts-before-after.html](contracts-before-after.html) | Today vs a proposed `Contracts/` extract. Three pictures, same boxes, arrows change. Prose: [contracts-before-after.md](contracts-before-after.md). |
| **Vizual in VS Code** | [vizual.md](vizual.md) | Rangga Gunarto’s Vizual extension graphs *code files*. This folder graphs *game flow*. Both are useful. |

## How to look at the diagrams

- **Markdown preview** (`Ctrl+Shift+V` on a `.md` file) draws the mermaid graphs in VS Code.
- **Simple Browser** opens [graph.html](graph.html), [nanachef-architecture-visualizer.html](nanachef-architecture-visualizer.html), or [contracts-before-after.html](contracts-before-after.html) inside the editor: Command Palette → `Simple Browser: Show`, then paste the file path, or right-click the file → **Open in Default Browser**. Keys `1` `2` `3` switch pictures.
- **Vizual** (`Vizual: Open Project Graph`) shows folders → files → classes. It cannot import these diagrams. Point it at `Assets/Scripts` — see [vizual.md](vizual.md).

## How to read an arrow

| Line | Meaning |
|------|---------|
| Solid | This module **does** something to that one (writes, calls, drives). |
| Dotted | This module **looks** at that one (reads, never writes). |
| Gold | “You can take this.” |
| Blue ghost | “This is where it lives.” |
| Green | “This one is put away.” |

The words stay light. The pictures carry the wiring.
