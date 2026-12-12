# Nanachef docs

The docs for Nanachef, a game where you stand behind Nanachi in her hideout and help her cook (Unity 6 / URP). The game itself lives in its own private repo. The code these pages name (`Assets/Scripts/…`, `Assets/Shaders/…`) is there, and each explanation in the field guide names the game commit it was written against.

**Read them online:** <https://frisccy.github.io/nanachef-docs/> opens the land field guide. Every other page is served under the same address by its path here, for example <https://frisccy.github.io/nanachef-docs/profiler.html> or <https://frisccy.github.io/nanachef-docs/systems/graph.html>. Markdown pages read best here on GitHub, which draws their mermaid diagrams.

| Doc | What it is |
|---|---|
| [index.html](index.html) | **Land scene field guide**, versioned. Every module has tabs: the latest explanation is selected, and older ones stay readable so you can see it evolve. Live instruments run the current C# math for every module: Perlin, cliffs and flat tops, warp and pictures, mesh, biomes, rocks, stems, giants, goblet, snapping plates and debris, lip ridges, ground roots, foliage and ragdoll pressing, glowing butterfly swarms & luck, tears, vines, falls and chains, ripples, fog, mist, draw order, spawn, the home ground & trips (a new land every trip round the same home ground, her start, her door and the errand home), radar, controls, mobs with procedural lizards & corpses, the climbing rope, climbing the goblets themselves, and seated foot-bow archery & corpse carry. See [CLAUDE.md](CLAUDE.md) for how to add a version. |
| [profiler.html](profiler.html) | Drop a Chrome/Edge Performance JSON. Charts frame time vs JS vs GPU, names the worst FPS hitch. |
| [profiler2.html](profiler2.html) | FPS drop analyzer: pick a Chrome performance trace file and it lists the heaviest main-thread work over 16.6 ms, longest first. |
| [systems/README.md](systems/README.md) | Game systems: whole-game map, pickup chapter, interactive node graph. |
| [systems/contracts-before-after.html](systems/contracts-before-after.html) | Shared flags: today vs a proposed `Contracts/` extract (picture). [Markdown](systems/contracts-before-after.md) if you want mermaid in the editor. |
| [blender-hideout-walls.md](blender-hideout-walls.md) | Model Nanachi’s hideout walls in Blender (shortcuts, no image-to-3D). |
| [import-pmx-unity.md](import-pmx-unity.md) | Get a MikuMikuDance `.pmx` (plus its texture folders) into this Unity 6 / URP project. |
| [blender-pmx-to-fbx-unity.md](blender-pmx-to-fbx-unity.md) | Click-by-click: PMX in Blender → FBX in Unity. |
