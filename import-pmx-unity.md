# Import a PMX model into Unity

Unity **cannot** open a `.pmx` by itself. A PMX is a MikuMikuDance model. Textures live in **sibling folders** next to the file (often `tex`, `toon`, `spa` / `sph`). If you copy only the `.pmx`, every material will be pink or black.

This project is **Unity 6 / URP**. Do not drop the model onto the `L4/Base` VRChat shader.

## Keep the folder together

Copy the **whole unzipped folder**, not a single file:

```text
SomeModel/
  SomeModel.pmx
  tex/          (or bmp/, textures/, random Japanese names)
  toon/
  spa/          (sphere maps — optional)
  readme.txt    (license — read it)
```

Put that folder under something like `Assets/Downloads/mmd-model/` so Unity sees the `.pmx` **and** the texture files at the same relative paths the PMX expects.

**Do not rename texture folders** after import. PMX stores paths like `tex\body.png`. If you flatten everything into one folder, the importer can’t find them.

Avoid putting the pack in a path with weird symbols if textures fail to bind. ASCII folder names are safer.

## Pick a path

### A. Stay in Unity (easiest if you just want the mesh in the scene)

Install a PMX importer. Two that target modern Unity:

1. **Unity MMD Tools (UMT)** — [CandidumGames/UnityMMDTools](https://github.com/CandidumGames/UnityMMDTools)  
   Window → Package Manager → **+** → **Add package from git URL**:

   `https://github.com/CandidumGames/UnityMMDTools.git`

   Drop the `.pmx` **and** its texture folders into `Assets`. Select the `.pmx` in the Project window. It should spawn mesh, bones, materials, morphs as sub-assets.

   Without [lilToon](https://github.com/lilxyzw/lilToon), UMT falls back to **URP Unlit**. That’s fine for a first look. For this project’s look, swap materials to your URP/toon shaders after import (same rule as Nanachi: not `L4/Base`).

2. **unity-mmd-loader** — [yohawing/unity-mmd-loader](https://github.com/yohawing/unity-mmd-loader)  
   Built around Unity 6 / URP. Same idea: PMX + textures in the project, drag the imported asset into the scene.

Then: drag the imported model into the Hierarchy. Scale is often huge or tiny compared to Nanachi (Armature **100** on her). Use the root transform scale until it matches the kitchen, don’t guess bone scale.

### B. Blender → FBX (step by step)

Use this if you want a normal Unity prefab. Full click-by-click: [blender-pmx-to-fbx-unity.md](blender-pmx-to-fbx-unity.md).

If Blender shows textures but Unity doesn’t: that’s expected until you **Convert to Blender** (Principled BSDF) before export, **or** copy the original `tex/` folder into Unity and plug Base Maps by hand. Details in that doc.

## After it’s in the scene

| Check | What to do |
|-------|------------|
| Pink / missing textures | The `.pmx` is in Unity but `tex/` isn’t next to it, or paths broke. Reimport the **whole folder**. |
| Black / too dark | URP Lit + MMD toon textures often need a higher color or Unlit/toon. |
| Facing the wrong way | Rotate the **root** 180° on Y. Don’t rotate every bone. |
| Tiny or gigantic | Scale the root. Don’t set individual bone scales like Nanachi’s Armature 100 unless this export used the same Blender pipeline. |
| Physics hair / bones explode | Turn off MMD rigid bodies for a static prop. Enable later if you actually want MMD physics. |

## Hard rules

| Don’t | Why |
|-------|-----|
| Don’t import only the `.pmx` | Textures are separate files. The PMX just points at them. |
| Don’t commit a model whose readme forbids redistribution | Many MMD packs ban games, VRChat, or public repos. Keep it local if that’s the case. |
| Don’t expect VMD dances to just work | Motion is a second file (`.vmd`) and needs the same importer or a bake to `AnimationClip`. |
| Don’t use this as a drop-in replacement for Nanachi’s L4 rig | Different skeleton, scale, and shaders. Treat it as a separate character or prop. |

## If you only needed a static mesh

Path B, then delete the armature in Blender before export (or export mesh only). You get a textured prop with no MMD IK/physics. That’s the least painful option for a background character or statue.
