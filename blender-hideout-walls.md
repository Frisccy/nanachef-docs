# Nanachi hideout walls in Blender

You already have a grass shader. This is only the **walls**: a cluster of thick round rooms, built from the **top-down floorplan**. Do not image-to-3D. Do not start from a cube and bevel it — that makes a rounded box, not this hideout.

Use **top view** the whole time: `Numpad 7`. Turn on X-ray: `Alt+Z`.

## Setup (once)

1. `A` then `X` → Delete (remove the default cube).
2. `Shift+A` → Mesh → Circle. In the little box that pops up (bottom left), set **Vertices: 32**.
3. `S` then type `4` then `Enter` (main room size). Leave it sitting on the floor.

That’s your **central room**. Everything else is a smaller circle glued onto this one.

## 1. Lay out the rooms (still looking down)

Stay in **Object Mode**. Duplicate the circle for each pod:

| Room | Shortcut |
|------|----------|
| Duplicate | `Shift+D`, then `G` to drag it off to the side |
| Scale it smaller | `S` |
| Nudge | `G`, then `X` or `Y` to slide on one axis |

Place them like the cutaway drawing:

- **Left** — bigger oval bedroom (`S`, then `S` then `Y` to squash it)
- **Top-left** — small mushroom circle
- **Right** — small kitchen circle
- **Top-right** — longer skinny oval for the water tunnel (`S` then `Y` or `X`)
- **Bottom** — small entrance circle

Overlap them so they **touch and slightly eat into** the main circle. Don’t leave gaps. Overlap is what makes doorways later.

When they look right: select all circles (`A`), `Ctrl+J` to **Join** into one object.

## 2. Turn the overlapping circles into one floor blob

`Tab` (Edit Mode).

1. `A` to select everything.
2. `F` to fill each circle with a face (if a circle didn’t fill, select its verts with `Alt`+click an edge, then `F`).
3. `A` then `M` → **By Distance** (Merge). This welds overlapping points.

You now have a pancake shaped like the hideout.

If merge didn’t glue rooms together, that’s fine: in Object Mode add a **Boolean** modifier → Union on the extra rooms, then **Apply**. Same result.

## 3. Pull the walls up (this is the “extend”)

`Tab` → Edit Mode.

1. `A` (all faces).
2. `E` then `Z` then move up (try `2` then `Enter`). That’s the **wall height**.
3. You now have a solid “cake” of the whole hideout.

To hollow it (thick walls, not a solid rock):

1. Select the **top faces** of every room (`Z` → Wireframe helps; click faces).
2. `I` (Inset). Drag until you see a thick rim — that’s your **wall thickness**. Don’t go too thin.
3. `E` then `Z` then drag **down** almost to the floor, leave a little so you still have a floor.

You now have rooms with thick walls. Put the grass shader on the floor later.

## 4. Cut doors between rooms

Where two rooms overlap, there’s a wall in the way.

1. `Ctrl+R` (loop cut) on that wall, scroll the mouse wheel for 1–2 extra loops, click to place.
2. Select the faces in the middle of the doorway.
3. `X` → **Faces** (delete).

That’s “cut this side.” Do that for:

- Main room ↔ bedroom
- Main room ↔ kitchen
- Main room ↔ mushroom room
- Main room ↔ water tunnel
- Main room ↔ entrance

If the hole looks jagged: select the doorway’s rim (`Alt`+click an edge), then `Ctrl+B` (Bevel) and drag a little so it becomes a round arch.

## 5. Round everything (bevel last)

`Tab` out to Object Mode.

1. Add modifier: **Bevel**. Amount: small. Segments: `3`.
2. Add modifier: **Subdivision Surface** (Levels: `1` or `2`).

That’s what makes it look carved out of a gourd instead of Lego. **Do this last**, after doors exist, or the bevel will fight you.

If the top rim is too sharp: in Edit Mode select the top edge loop (`Alt`+click), `Ctrl+B`, drag.

## 6. Make it lumpy (optional, 30 seconds)

`Tab` → Edit Mode. Turn on Proportional Editing: `O`.

- `G` and drag a few verts outward. The white circle is the soft falloff — scroll the mouse wheel to grow/shrink it.
- Don’t sculpt details. Just a few bumps so it isn’t a perfect sphere cluster.

## Shortcut cheat sheet

| What you want | Keys |
|---------------|------|
| Add mesh | `Shift+A` |
| Edit / Object mode | `Tab` |
| Move / Rotate / Scale | `G` / `R` / `S` |
| Lock to an axis | then `X`, `Y`, or `Z` |
| Duplicate | `Shift+D` |
| Extrude (“extend this”) | `E` |
| Inset (thicken inward) | `I` |
| Loop cut | `Ctrl+R` |
| Bevel | `Ctrl+B` |
| Delete faces | `X` → Faces |
| Fill a hole | `F` |
| Select a ring of edges | `Alt`+click an edge |
| Proportional editing | `O` |
| Top view | `Numpad 7` |
| X-ray | `Alt+Z` |
| Undo | `Ctrl+Z` |

## What not to do

- Don’t image-to-3D. This floorplan is faster by hand.
- Don’t model shelves, jars, or the ladder yet. Walls first, then props as separate objects.
- Don’t apply Subdivision until the doors are cut. Smooth-first makes cutting miserable.
