# Nanachef docs

The docs for Nanachef, a game where you stand behind Nanachi in her hideout and help her cook (Unity 6 / URP). The game itself lives in its own private repo. The code these pages name (`Assets/Scripts/…`, `Assets/Shaders/…`) is there, and each explanation in the field guide names the game commit it was written against.

[Open the land field guide](https://frisccy.github.io/nanachef-docs/) to try the interactive examples. Each section opens at its latest version. Earlier tabs preserve previous explanations and, where available, the instruments that went with them.

## Land guide · Nanachef 0.11.1 · 15 December 2026

The guide follows game commit `e8f1cd52`. Open the [file index](https://frisccy.github.io/nanachef-docs/#files) for the Unity scripts, EditMode checks and the new Game view preview. The v102 tab covers the preceding six commits through `59f722fe`.

### On the land · 8–15 December 2026

Each trip starts in a new landscape around the same home. [Gather mushrooms, flowers and bitterleaf](https://frisccy.github.io/nanachef-docs/#home), then follow the gusts and the light-blue radar marker back to the pantry. On foot, use **1** for empty hands, **2** for the rope and **3** for the bow. The mouse wheel zooms. Hold **Z** to slow time and switch characters.

[Flying mounts](https://frisccy.github.io/nanachef-docs/#flyers) now travel in flocks, land and walk among the plants. Press **X** on foot to whistle for a leader. Climb to the neck to pilot a flyer. A nearby [companion](https://frisccy.github.io/nanachef-docs/#companion) can climb onto Nanachi’s back as she goes up a goblet on a rope.

In 0.11.1, look for up to four extra herds in nearby bowls. Follow a moving animal’s wake through the steam or fly low over the valley to see how the terrain limits a dive.

The week’s fixes also cover the camera during falls, ragdoll recovery, terrain collisions, quest tracking after a trip and saving conversations in Convo Writer.

| Try this | Where to look |
|---|---|
| Pick the rope with 2, aim at a moving flyer and take the reins | [Controls](https://frisccy.github.io/nanachef-docs/#controls) · [Rope](https://frisccy.github.io/nanachef-docs/#ladder) · [Flyers](https://frisccy.github.io/nanachef-docs/#flyers) |
| Set camera pitch to −45° and reduce the room above clearance to zero | [Flight controls](https://frisccy.github.io/nanachef-docs/#flyers) |
| Zoom in to see individual tufts, or try Character › Fur › Enlarged on imported Nanachi | [Herds and coats](https://frisccy.github.io/nanachef-docs/#mobs) · [Climbing](https://frisccy.github.io/nanachef-docs/#climb) |
| Play a gust across the field and goblet rim, then switch the upper row to bushes or cave grass | [The gust reaches the rim](https://frisccy.github.io/nanachef-docs/#foliage) |
| Follow the same gust through the grass, mist and flocks | [Grass](https://frisccy.github.io/nanachef-docs/#vegetation) · [Steam](https://frisccy.github.io/nanachef-docs/#mist) · [Events](https://frisccy.github.io/nanachef-docs/#events) |
| Find home by the light-blue pip and the pillar | [Radar](https://frisccy.github.io/nanachef-docs/#radar) · [Home](https://frisccy.github.io/nanachef-docs/#home) |
| Look down a trap door and compare two trips at the same cave entrance | [Caves on the home ground](https://frisccy.github.io/nanachef-docs/#caves) |
| Pick up a small animal after it settles or check how long a fallen flyer stays | [Bodies on the land](https://frisccy.github.io/nanachef-docs/#items) |
| Change a Japanese translation and trigger the line again | [Conversation timing](https://frisccy.github.io/nanachef-docs/#talk) |

## All docs

GitHub renders the diagrams in the Markdown pages. The HTML pages also work from a local checkout.

| Doc | What it is |
|---|---|
| [index.html](index.html) | Land scene field guide. Explore terrain, goblets, weather, wildlife, controls and the party. See [CLAUDE.md](CLAUDE.md) for versioning instructions. |
| [profiler.html](profiler.html) | Drop a Chrome/Edge Performance JSON. Charts frame time vs JS vs GPU, names the worst FPS hitch. |
| [profiler2.html](profiler2.html) | FPS drop analyzer: pick a Chrome performance trace file and it lists the heaviest main-thread work over 16.6 ms, longest first. |
| [systems/README.md](systems/README.md) | Game systems: whole-game map, pickup chapter, interactive node graph. |
| [systems/contracts-before-after.html](systems/contracts-before-after.html) | Shared flags: today vs a proposed `Contracts/` extract (picture). [Markdown](systems/contracts-before-after.md) if you want mermaid in the editor. |
| [blender-hideout-walls.md](blender-hideout-walls.md) | Model Nanachi’s hideout walls in Blender (shortcuts, no image-to-3D). |
| [import-pmx-unity.md](import-pmx-unity.md) | Get a MikuMikuDance `.pmx` (plus its texture folders) into this Unity 6 / URP project. |
| [blender-pmx-to-fbx-unity.md](blender-pmx-to-fbx-unity.md) | Click-by-click: PMX in Blender → FBX in Unity. |
