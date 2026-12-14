# Nanachef docs

The docs for Nanachef, a game where you stand behind Nanachi in her hideout and help her cook (Unity 6 / URP). The game itself lives in its own private repo. The code these pages name (`Assets/Scripts/…`, `Assets/Shaders/…`) is there, and each explanation in the field guide names the game commit it was written against.

[Open the land field guide](https://frisccy.github.io/nanachef-docs/) to try the interactive examples. Each section opens at its latest version. Earlier tabs preserve previous explanations and, where available, the instruments that went with them.

## Land guide · 13 December 2026

The [file index](https://frisccy.github.io/nanachef-docs/#files) covers six game commits after `632f7da` through `59f722fe`.

| Try this | Where to look |
|---|---|
| Pick the rope with 2, aim at a moving flyer and take the reins | [Controls](https://frisccy.github.io/nanachef-docs/#controls) · [Rope](https://frisccy.github.io/nanachef-docs/#ladder) · [Flyers](https://frisccy.github.io/nanachef-docs/#flyers) |
| Compare the ground animals, test the coat thresholds and steer a mount | [Herds and coats](https://frisccy.github.io/nanachef-docs/#mobs) · [Climbing](https://frisccy.github.io/nanachef-docs/#climb) |
| Watch a gust cross the grass, then trace its effect on the mist and flocks | [Grass](https://frisccy.github.io/nanachef-docs/#vegetation) · [Steam](https://frisccy.github.io/nanachef-docs/#mist) · [Events](https://frisccy.github.io/nanachef-docs/#events) |
| Find home by the light-blue pip and the pillar | [Radar](https://frisccy.github.io/nanachef-docs/#radar) · [Home](https://frisccy.github.io/nanachef-docs/#home) |
| Compare an English line with a Japanese one | [Conversation timing](https://frisccy.github.io/nanachef-docs/#talk) |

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
