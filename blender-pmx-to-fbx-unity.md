# PMX in Blender → FBX in Unity

Unity does not read `.pmx`. Blender does (with an add-on). You import the model **with its texture folders still next to the `.pmx`**, export one `.fbx` plus textures, then drop that into this project.

Do **not** use CATS “Fix Model” unless you are targeting VRChat. You don’t need it for Nanachef.

## 0. Don’t break the texture folders

Keep this layout. Do not flatten or rename folders before Blender import:

```text
SomeModel/
  SomeModel.pmx
  tex/          (or bmp/, textures/, Japanese names)
  toon/
  spa/          (optional sphere maps)
```

## 1. Install MMD Tools in Blender 4.2+

1. `Edit` → `Preferences` → `System` → enable **Allow Online Access**.
2. `Edit` → `Preferences` → **Get Extensions**.
3. Search **MMD Tools** → Install.
4. Confirm it’s enabled under `Add-ons` (`mmd_tools`).

Older Blender (3.6): download a v2 zip from [MMD-Blender/blender_mmd_tools](https://github.com/MMD-Blender/blender_mmd_tools) and `Install from Disk`.

## 2. Import the PMX

1. New file (`File` → `New` → General). Delete the cube (`A`, `X`).
2. `File` → `Import` → **MikuMikuDance Model (.pmd, .pmx)**.
3. Click the `.pmx` **inside** that intact folder.
4. Bottom-left import options (open the panel if it’s collapsed):
   - **Scale:** `0.08` (MMD units → roughly meters). If they come in huge, try `0.01`. If tiny, try `1`.
   - Leave **Clean Model** on if you see it.
   - You can leave morphs on; they become shape keys.
5. Import.

In the viewport you should see the character textured. If they’re white/pink, Blender didn’t find `tex/` — you pointed at a copy of the `.pmx` that isn’t next to the folders.

`N` (sidebar) → **MMD** tab is optional. You don’t need it for a one-shot FBX.

## 3. Strip MMD physics (do this)

MMD rigid bodies and joints export as junk empties and will fight Unity.

In the Outliner:

1. Find collections named like **Rigidbodies** / **Joints** (or empties parented under the model).
2. Select them → `X` delete.

Leave **Armature** + **meshes**. You can leave the top Empty (model name) as parent.

Optional static prop: select the armature, `X` delete it too, then export mesh only.

## 4. Quick cleanup

1. Select the armature (or the root Empty). `Ctrl+A` → **All Transforms**.
2. If they face the wrong way in Blender’s front view (`Numpad 1`), rotate the **root** on Z (`R`, `Z`, `180`) then `Ctrl+A` → All Transforms again. Don’t rotate individual bones.
3. `Tab` into a mesh, check it isn’t inside-out. If it is: `A`, `Alt+N` → **Recalculate Outside**.

Skip sculpting, skip remesh. You’re only converting.

## 4b. Convert materials (required or Unity gets no textures)

Blender **showing** textures ≠ FBX **containing** textures.

MMD Tools plugs images into an `MMDShaderDev` node group. The FBX exporter only writes textures that sit on a **Principled BSDF → Base Color** socket. If you skip this step, Unity imports a grey/white/pink mesh even though Blender looked fine.

1. Select the **mesh** (not only the armature). `Shift`+click every body mesh if they’re split.
2. `N` (right sidebar) → **MMD** tab → **Model Setup** → Material → **Convert to Blender**.
3. Bottom-left operator box (`F9` if it vanished): keep **Convert to Principled BSDF** on, **Clean Nodes** on.
4. Check it worked: select the mesh → Shader Editor. You want **Image Texture → Principled BSDF**. If you still see `MMDShaderDev`, conversion didn’t run (wrong object selected).

Shortcut if the sidebar isn’t there: `F3` → type `Convert Materials` → run it on the selected meshes.

## 5. Export FBX

1. Select **armature + all body meshes** (Outliner: `Shift`+click). Don’t select lights/cameras.
2. `File` → `Export` → **FBX (.fbx)**.
3. Check **Selected Objects** (or you’ll export the whole scene).
4. Set these in the right-hand panel:

| Group | Setting | Value |
|-------|---------|--------|
| Include | Object Types | **Armature** + **Mesh** only |
| Transform | Scale | `1.00` |
| Transform | Apply Scalings | **FBX All** |
| Transform | Forward | **-Z Forward** |
| Transform | Up | **Y Up** |
| Armature | Add Leaf Bones | **off** (important) |
| Armature | Primary Bone Axis | **Y Axis** |
| Armature | Secondary Bone Axis | **X Axis** |
| Geometry | Apply Modifiers | on |
| Animation | Bake Animation | **off** unless you imported a VMD |

5. **Textures (both of these, or Unity still gets nothing):**
   - Path Mode → **COPY**
   - Click the **file-box icon** to the **right** of Path Mode so it lights up. That’s “embed/copy textures.” COPY without that icon still drops the images.

   After export you should see `model.fbx` **and** either a `.fbm` folder or loose PNG/BMP/TGA files next to it. If you only got a lone `.fbx`, textures were not connected (go back to 4b).

6. Save into a new folder, e.g. `NanachiPMX_FBX/`.

## 6. Drop it in Unity

1. Copy that **whole export folder** into `Assets/Downloads/` (FBX + copied textures).
2. Wait for the import to finish.
3. Click the **FBX** in the Project window (not a mesh sub-asset).

**Model tab**

- Scale Factor: `1`. If they’re still huge/tiny vs Nanachi, change this (try `0.01` or `100`) rather than scaling random bones.
- Mesh Compression: off until it looks right.

**Rig tab**

- Animation Type: **Generic** first (always works).
- **Humanoid** only if you need retargeting. Click **Configure…** and map Hips / Spine / Head / Hands. MMD bone names often fail auto-map; fix or stay Generic.

**Materials tab**

- If **Extract Textures…** is greyed out, the FBX has no texture references. Re-do 4b and 5. Don’t fight Unity.
- If it’s clickable: **Extract Textures…** into the same folder, then **Extract Materials…** into `Assets/Downloads/.../Materials`.

4. Drag the FBX (or the generated prefab) into the scene. URP will still look wrong until you switch shaders (next section).

## 7. Fix pink / black in URP

This project is URP. Extracted materials may still be Built-in or empty.

For each material on the character:

1. Shader → **Universal Render Pipeline / Lit** (or your toon shader). **Not** `L4/Base`.
2. Base Map ← the old PMX **diffuse** from `tex/` (the color texture, not the toon.bmp).
3. If the model used **alpha** (hair, lashes): Surface Type → **Transparent**, and plug the same texture’s alpha.
4. Ignore `spa` / `sph` sphere maps unless you care; they are not a URP slot.

If everything is magenta: textures didn’t sit next to the FBX. Re-export after **Convert to Blender**, Path Mode **COPY** + the box icon, or skip FBX textures and assign by hand (below).

## Fastest fix if Unity already has a naked FBX

Don’t re-import the PMX. Copy the original model’s **`tex/`** folder (the one that worked in Blender) into Unity **next to the FBX**.

1. Select the FBX → Materials → **Extract Materials…**
2. Open a material. Shader → **Universal Render Pipeline / Lit**.
3. Drag the matching PNG/BMP from `tex/` onto **Base Map**. Skip `toon*.bmp` and `spa`/`sph` files.
4. Hair / lashes: Surface Type → **Transparent**.

Material names in Unity usually match the PMX material names, so you can pair them by name. This always works because Unity never needed the FBX to carry textures — it just needs the image files in the project.

## Scale vs Nanachi

Nanachi’s **Armature is 100** because of a Blender export. Do **not** copy that onto this FBX unless you exported the same way.

Match height by scaling the **root GameObject** in the scene, or the FBX Scale Factor. Eyeball against her in the kitchen.

## If you only wanted a statue

After import in Blender: delete the armature, `Ctrl+A` on the mesh, export Mesh only. No Rig tab to fight, no MMD IK.

## Common failures

| What you see | Cause | Fix |
|--------------|-------|-----|
| Textured in Blender, naked in Unity | MMD shader nodes never became Principled BSDF | **Convert to Blender**, then re-export, **or** copy `tex/` into Unity and assign Base Maps |
| Extract Textures greyed out | FBX has no image slots | Same as above |
| Only a `.fbx`, no `.fbm` / images | Path Mode COPY without the box icon, or textures not on Principled | Convert materials; COPY **and** light up the box icon |
| White in Blender | `.pmx` copied without `tex/` | Import from the original unzipped folder |
| Extra cubes / spheres in Unity | Rigid bodies exported | Delete Rigidbodies/Joints in Blender, re-export |
| Extra tiny bones at every tip | Leaf bones | Export with **Add Leaf Bones** off |
| Character faces -Z in Unity | Forward/Up wrong | Re-export **-Z Forward**, **Y Up** |
| Humanoid “invalid avatar” | MMD names don’t map | Use **Generic**, or Configure the map |
| License / missing textures in git | Pack forbids redistribution | Keep the model local; don’t commit it |
