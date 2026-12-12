# Shared flags: before and after

Walking compiles against the debug overlay to read one bool. That is the whole problem, in one line.

This page is the **picture**. The clickable version with the three-way comparison is [contracts-before-after.html](contracts-before-after.html).

A proposed extract would move those shared facts into `Assets/Scripts/Contracts/` so behaviour classes stop reaching sideways into each other for a name, a pause flag, or a yes/no. Runtime behaviour is supposed to stay identical. The pictures below compare **today**, **what the brief promised**, and **what you would actually get**.

---

## How to read an arrow

| Line | Meaning |
|------|---------|
| **Orange, dotted** | “I only need a fact from you.” A bool, a name, a nested type. |
| **Grey, solid** | “I actually *do* something with you.” A call, a setup, a real object. |
| **Green floor** | The new `Contracts/` folder. Nothing in the game is allowed to live in it except shared facts. |

A **knot** is a group of files that all need each other. You cannot lift one out without taking the rest.

---

## The whole problem, in one line

Today, walking asks the debug overlay whether it is up, so the arrow keys can page it instead of moving her:

```mermaid
flowchart LR
  Walk["GameplayInput<br/>walking"] -->|"reads OverlayOn"| Overlay["VrPerfHud<br/>debug overlay"]
```

After, both point down at a shared fact. Neither file compiles against the other for that bool:

```mermaid
flowchart TB
  Walk["GameplayInput"] --> Fact["GameState.OverlayOn"]
  Overlay["VrPerfHud"] --> Fact
```

Same frame, same bool, same feel. The overlay still *writes* the value. Walking only *reads* it.

---

## Today — one knot

About **117** production C# files. Roughly **60** of them sit in one knot. Orange threads are a big part of why it *looks* like architecture. Many of them are just “I needed your flag.”

```mermaid
flowchart TB
  Hud["Hud"]
  Menu["MenuPause"]
  Wake["WakeFromBed"]
  Sleep["SleepDoor"]
  Walk["GameplayInput"]
  Arms["VrArmGuide"]
  Overlay["VrPerfHud"]
  Keys["DebugHotkeys"]
  Home["PropHome"]
  Graph["XpbdGraph"]
  Solver["XpbdSolver"]

  Walk -.->|Paused| Menu
  Walk -.->|Phase| Hud
  Walk -.->|OverlayOn| Overlay
  Arms -.->|Paused| Menu
  Arms -.->|Phase| Hud
  Arms -.->|OverlayOn| Overlay
  Home -.->|HoldingProps| Wake
  Menu -.->|Busy| Sleep
  Wake -.->|Busy| Sleep
  Keys -.->|OverlayOn| Overlay
  Overlay -.->|Chord / Label| Keys
  Graph -.->|DistanceConstraint| Solver

  Wake -->|Show / On| Hud
  Menu -->|Show| Hud
  Hud -->|Ensure companions| Menu
  Graph -->|ProjectTethers| Solver
```

Dotted orange is the proposed move. Solid grey stays: Hud still installs the menu, wake still mounts views, the cloth solver still *solves*.

---

## What would move

Four slices. They are not the same kind of thing.

```mermaid
flowchart LR
  subgraph A["A · types"]
    DC["DistanceConstraint"]
    VC["VolumeConstraint"]
  end
  subgraph B["B · helpers"]
    Draw["Chord, Label,<br/>OverlayDraw, …"]
  end
  subgraph C["C · UI facts"]
    UI["ObjectName, Phase,<br/>MenuPhase, Paused"]
  end
  subgraph D["D · play facts"]
    GS["HoldingProps,<br/>OverlayOn, Busy"]
  end
  A --> Floor["Contracts/"]
  B --> Floor
  C --> Floor
  D --> Floor
```

| Slice | New file | What leaves the behaviour class | Simple picture |
|-------|----------|----------------------------------|----------------|
| **A** | `Contracts/XpbdTypes.cs` | Two nested structs | The cloth graph stops saying `XpbdSolver.DistanceConstraint` and just says `DistanceConstraint`. |
| **B** | `Contracts/DebugDraw.cs` | Overlay helpers | Digit keys, labels, “is this overlay on.” **Half of this cannot move as listed** — see below. |
| **C** | `Contracts/UiState.cs` | HUD name, phase, pause | Publishers look up `UiState.ObjectName` instead of compiling against `Hud` for a string. |
| **D** | `Contracts/GameState.cs` | Freeze-props, overlay-up, fade-busy | Tidy and walking read a fact, not a person. |

---

## After they promised

Orange threads all point **down**. The knot collapses to about **nine** files you are told not to touch. Everyone else can be reasoned about on its own.

```mermaid
flowchart TB
  Walk["GameplayInput"]
  Overlay["VrPerfHud"]
  Home["PropHome"]
  Menu["MenuPause"]
  Hud["Hud"]
  Graph["XpbdGraph"]
  Solver["XpbdSolver"]

  subgraph contracts["Contracts/  — nobody in here may know about the game"]
    Ui["UiState"]
    Gs["GameState"]
    Draw["DebugDraw"]
    Xt["XpbdTypes"]
  end

  Walk --> Ui
  Walk --> Gs
  Overlay --> Gs
  Overlay --> Draw
  Home --> Gs
  Menu --> Ui
  Menu --> Gs
  Hud --> Ui
  Graph --> Xt
  Graph -->|still solves| Solver
  Hud -->|still installs| Menu
```

That is the **sales picture**. It is what the brief asked the end measurement to look like.

---

## After you would actually get

The orange threads really do point down. That part is true, and it is worth doing.

The knot does **not** fall to nine files. Grey arrows are real architecture:

- `Hud` still brings `MenuPause` up with it.
- `WakeFromBed` still calls `Hud.On` / `Hud.Show` (the brief leaves that API alone).
- `XpbdGraph` still calls `XpbdSolver.ProjectTethers`.
- Hands, the walk ball, and props still know each other.

```mermaid
flowchart TB
  subgraph knot["The knot is still here"]
    Hud["Hud"]
    Menu["MenuPause"]
    Wake["WakeFromBed"]
    Walk["GameplayInput"]
    Home["PropHome"]
    Solver["XpbdSolver"]
    Graph["XpbdGraph"]
  end

  subgraph contracts["Contracts/"]
    Ui["UiState"]
    Gs["GameState"]
    Xt["XpbdTypes"]
  end

  Walk --> Ui
  Walk --> Gs
  Home --> Gs
  Menu --> Ui
  Menu --> Gs
  Hud --> Ui
  Graph --> Xt

  Wake -->|On / Show| Hud
  Menu -->|Show| Hud
  Hud -->|Ensure| Menu
  Graph -->|ProjectTethers| Solver
  Wake -->|Abandon| Menu
```

Walking **does** stop compiling against the overlay, the HUD, and the pause class for flags. That is a real win for `GameplayInput`. The hideout as a whole is still one knot.

---

## Slice A — clean

Before, the cloth graph names a type that lives *inside* the solver:

```mermaid
flowchart LR
  Graph["XpbdGraph"] -->|"XpbdSolver.DistanceConstraint"| Solver["XpbdSolver"]
```

After, the struct is a neighbour, not a nested name. The graph still calls the solver to *run* a step:

```mermaid
flowchart LR
  Graph["XpbdGraph"] --> Types["DistanceConstraint"]
  Graph -->|"ProjectTethers"| Solver["XpbdSolver"]
```

This slice is safe. 29 mentions in `XpbdGraph.cs` today. No Unity types, no gameplay types.

---

## Slice B — the one that cannot move as written

The brief wants `Chord`, `CaptureNearOrigin`, `Label`, and the overlay helpers in a folder that **must not know about the rest of the project**.

```mermaid
flowchart TB
  subgraph listed["Listed as moving"]
    Chord["Chord(key)"]
    Cap["CaptureNearOrigin"]
    Lab["Label"]
    Draw["OverlayDraw / Cycle"]
  end
  Chord --> Input["NanachefInput"]
  Cap --> Ball["SphereMover"]
  Lab --> Digit["Digit — not listed"]
  Draw --> Mode["DebugOverlayMode — not listed"]
```

Those four arrows are the rest of the game. Putting them in `Contracts/` breaks the rule the brief set for itself.

What *could* move: the bool math (`OverlayDraw`, `CycleOverlay`, `NearMeters`) **if** the overlay enum moves with them. `Chord(KeyCode)` and `CaptureNearOrigin` should stay on `DebugHotkeys`.

---

## Slice C — flags, with one trap

| Fact | Today | After |
|------|-------|-------|
| HUD object name | `Hud.ObjectName` → `"HudHost"` | `UiState.ObjectName` |
| Menu phase name | `MenuPause.MenuPhase` → `"menu"` | `UiState.MenuPhase` |
| Is the menu up? | `MenuPause.Paused` (MenuPause writes) | `UiState.Paused` (MenuPause still writes) |
| Which view is mounted? | `Hud.Phase` — a **computed** getter | Hud **pushes** the string into `UiState` whenever it changes |

`Phase` is the trap. Today, destroying the HUD makes `Phase` read `"none"` because there is no instance. A push model that only updates on `Show` / `Hide` will leave the old string after teardown unless `OnDestroy` pushes `"none"` too.

`DebugHintHud` is a current caller of `Hud.ObjectName` and is **missing** from the brief’s file list.

---

## Slice D — the same shape as C

| Fact | Today | After |
|------|-------|-------|
| Props frozen until Play | `WakeFromBed.HoldingProps` | `GameState.HoldingProps` |
| Debug overlay up | `VrPerfHud.OverlayOn` | `GameState.OverlayOn` |
| Exit fade owns the lens | `SleepDoor.Busy` — **computed** | SleepDoor **pushes** the bool |

`Busy` is the trap. It is `_cut && phase is Close or Black`. Those fields change in reset, in `BeginCut`, and in the fade state machine. Miss one write and Esc / Resume / Exit desync.

---

## Side by side

```mermaid
flowchart LR
  subgraph now["Today"]
    N1["~60 files in one knot"]
    N2["Walking compiles against the overlay"]
    N3["Publishers Find Hud.ObjectName"]
    N4["Tidy reads WakeFromBed.HoldingProps"]
  end
  subgraph promised["Promised"]
    P1["Knot of ~9 files"]
    P2["Everyone points down at Contracts"]
    P3["Two leftover cycles, left alone"]
  end
  subgraph honest["What you'd get"]
    H1["Knot still large"]
    H2["Flag reads do point down"]
    H3["Hud / wake / XPBD still hold the knot"]
  end
```

| | Today | Promised after | What you would get |
|---|---|---|---|
| Biggest knot | ~60 files | ~9 files | Still a large knot |
| `GameplayInput` → overlay | Yes, one bool | Gone | **Gone** — this part is real |
| `Hud.ObjectName` callers | 7 scripts + tests | `UiState` | `UiState`, if the file list is grepped, not trusted |
| Cloth constraint types | Nested in the solver | Top-level in Contracts | **Same** — Slice A holds |
| Debug helpers | On `DebugHotkeys` | On `DebugDraw` | Only the pure ones can move |
| Feel in Play | — | Identical | Identical **if** computed flags are pushed on every mutation, including destroy and reset |

---

## What would actually feel better

You would stop opening `VrPerfHud.cs` to find out whether walking may use the arrow keys.

You would stop compiling a tidy glow against `WakeFromBed` for a freeze flag.

You would stop naming `XpbdSolver.DistanceConstraint` from every cloth file.

You would **not** suddenly be able to extract the HUD, the pause, the wake, or the arms into their own islands. Those still call each other on purpose.

---

## Open the picture

The three-way diagram (today / promised / honest), with the same nodes so the arrows are what change: [contracts-before-after.html](contracts-before-after.html).
