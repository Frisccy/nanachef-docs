# Pickup

She does not teleport a jar into her inventory. She walks over, a hand goes out, the jar sits in the palm, and if she lets go near the shelf it glides home.

That is the whole system. The rest of this page is who talks to whom so that feels true.

Interactive version (click nodes, play the loop): [graph.html](graph.html). Whole-game map: [nanachef.md](nanachef.md).

---

## How it feels

1. Press **V**. The camera eases onto her shoulder. Gloves come on. This is chore mode.
2. Point at a thing. If she can reach it, a gold pair of dots sits on it. Gold means *a click will work*.
3. **Left click** is her left hand. **Right click** is her right. The matching arm reaches. The thing pulls into the palm.
4. Carry it to the shelf. A faint blue copy of the thing appears where it belongs. When she can actually put it there, that copy goes **gold**.
5. Click again. The hand carries it in. Let go near home and it glides the last few centimetres. The tidy number ticks up.

A glow on something across the room is a lie. This system does not offer what the arm cannot honour.

---

## The loop

```mermaid
flowchart TB
  You["You"] --> V["V — chore mode"]
  V --> Aim["Pointer / palm / trigger"]
  Aim --> Offer{"Can she reach it?"}
  Offer -->|no| Ignore["No glow. Click does nothing."]
  Offer -->|yes| Gold["Gold hover"]
  Gold --> Click["Click / trigger"]
  Click --> Reach["Hand reaches"]
  Reach --> Grab["TryGrab"]
  Grab --> Palm["Thing sits in the palm"]
  Palm --> Carry["Carrying"]
  Carry --> Click2["Click again"]
  Click2 --> Near{"Home in reach?"}
  Near -->|yes| Place["Hand carries it to the shelf"]
  Near -->|no, looking at ghost| Wait["Do nothing — walk closer"]
  Near -->|no| Drop["Let go where she stands"]
  Place --> Glide["Glide the last bit home"]
  Drop --> Fall["Falls as physics"]
  Glide --> Park["Parked. Tidy count +1"]
```

---

## The cast

One director. A marker on every thing you can take. A memory of where it lives. A style sheet for gold and blue.

```mermaid
flowchart LR
  You["You"] --> Input["NanachefInput / XrTracking"]
  Input --> Guide["VrArmGuide<br/>the director"]

  Guide -->|hover| Marker["Grabbable<br/>gold emission"]
  Guide -->|grab / drop| Home["PropHome<br/>carried, glide, parked"]
  Guide -->|wrist goal| IK["Ghost wrist IK"]
  Guide -->|ignore boom| Cam["Follow camera"]

  Style["PropReturnStyle<br/>one asset for 121 props"] -.-> Marker
  Style -.-> Home
  Style -.-> Glow["PropTidyGlow<br/>ghost + Tab seek"]

  Home --> Count["PropTidyHud"]
  Count --> HUD["React HUD"]
```

| Name | Job, in one line | File |
|------|-------------------|------|
| **VrArmGuide** | Reads the click. Moves the hand. Grabs, holds, drops. | `Assets/Scripts/VrArmGuide.cs` |
| **Grabbable** | “You may pick this up.” Also the gold hover. Caps how fast a flung thing can go. | `Assets/Scripts/Kitchen/Grabbable.cs` |
| **PropHome** | Remembers the shelf pose. Unparks on grab. Glides home on a near drop. | `Assets/Scripts/Kitchen/PropHome.cs` |
| **PropReturnStyle** | Gold, blue, snap radius, glide time. One asset, not 121 copies. | `Assets/Resources/PropReturnStyle.asset` |
| **PropTidyGlow** | Draws the ghost on the shelf, and Tab’s “where is the mess” glow. | `Assets/Scripts/Kitchen/PropTidyGlow.cs` |
| **PropTidyHud** | Counts parked props. Pushes the number to the HUD. | `Assets/Scripts/Kitchen/PropTidyHud.cs` |
| **GrabSuppressVolume** | A bowl can hide the food sitting in it from the palm query. | `Assets/Scripts/Kitchen/GrabSuppressVolume.cs` |

`Grabbable` adds `PropHome` at play start. The scene does not need a home component authored on every jar.

---

## Latch is not grab

Two different verbs. Mixing them up is how a clenched hand used to swallow whatever it drifted past.

```mermaid
flowchart TB
  subgraph latch["Latch — take her wrist"]
    Squeeze["Grip / pinch / Alt+LMB"] --> Bind["This glove binds her closest free wrist"]
    Bind --> Drag["Wrist stays where it is, then follows glove motion"]
  end

  subgraph grab["Grab — take a thing"]
    Point["Click / trigger"] --> Hand["That hand reaches the pointed prop"]
    Hand --> Palm["Prop becomes kinematic and follows the palm"]
  end

  latch -.->|"needed for trigger grab on a controller"| grab
```

- **Latch** = your glove is now driving her arm.
- **Grab** = that arm is now holding a world object.
- A **pinch or squeeze never picks up a prop**. Only a click (hands / desktop) or a trigger (physical controller, arm already latched).
- Unlatching drops whatever that arm was holding.

Closest wrist, not left-on-left. After you walk around her, your right glove can drive her left hand.

---

## How you pick something up

`VrArmGuide` picks a grab mode from what you are actually holding.

```mermaid
flowchart TB
  Auto["GrabInputMode.Auto"] --> Kind{"What is live?"}
  Kind -->|physical controller + stick| Trig["ControllerTrigger"]
  Kind -->|tracked hands| Ptr["Pointer — clicks"]
  Kind -->|desktop| Mouse["MouseRMB under Alt, clicks otherwise"]

  Trig --> T1["Arm must be latched"]
  T1 --> T2["Hold trigger ≥ 0.5"]
  T2 --> T3["Nearest Grabbable in the palm sphere"]

  Ptr --> P1["Magnet picks a prop in the aim cone"]
  P1 --> P2["Left click = her left, right click = her right"]
  P2 --> P3["Only if PointInReach"]

  Mouse --> M1["Alt+LMB latch"]
  M1 --> M2["Alt+RMB hold grabs"]
```

### Desktop / tracked hands (the usual path)

| Input | What happens |
|-------|----------------|
| **V** | Chore mode. Close shot. Gloves on. |
| **Left click** | Her **left** hand goes and gets what the pointer is on. |
| **Right click** | Her **right** hand does. |
| **Click again** | If home is in reach: put it away. If you are pointing at the ghost but cannot reach: nothing (walk closer). Else: drop. |
| **F** | Panic. Drop both, cancel a reach, or unlatch. |
| **Tab** (hold) | Light the mess where it lies. If she is carrying something, also show that shelf from anywhere. |
| **Left Alt** | Old glove puppet. Moves the glove with the mouse. Clicks do not send a hand. |

### Physical controller

| Input | What happens |
|-------|----------------|
| **Grip** 0.7, rising edge | Toggle latch. Must open first. |
| **Trigger** 0.5, hold | Grab nearest in the palm, on the latched arm. Release drops. |

---

## Aim: the magnet

The pointer is not a thin laser you have to land on a spoon.

```mermaid
flowchart LR
  Cam["Cinema camera"] --> Ray["Centre of the view"]
  Ray --> Cone["Cone ~22°"]
  Cone --> Sweep["Overlap in reach"]
  Sweep --> Score["Score: in cone, visible, reachable"]
  Score --> Stick["Last frame's pick gets a small hold so it does not flicker"]
  Stick --> Pick["Grabbable + rigidbody"]
  Pick --> Dots["PointerDotCursor — two discs"]
  Dots --> Bright["Bright = that hand can take it"]
  Dots --> Faint["Faint = a step short"]
  Dots --> Gone["Gone = that hand is not in the running"]
```

Reach is measured from the **shoulder she will fold onto**, not from where she is standing with her arms down. Leaning over the counter counts. A click on a jar across the room does nothing.

The gold hover on the prop itself is off on desktop — the pair of dots already said the same thing. Headset / pointer mode still lights the prop, because there is no pair of dots there.

---

## A click, beat by beat

This is the `MouseHand` state machine inside `VrArmGuide`. Left and right each have one.

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Reaching: click a reachable prop
  Reaching --> Carrying: palm overlaps grab point
  Reaching --> Idle: timeout / out of reach / click again
  Carrying --> Placing: click while home is in reach
  Carrying --> Idle: click elsewhere, or F — drop
  Placing --> Idle: inside snap radius, or timeout
```

```mermaid
sequenceDiagram
  actor You
  participant Guide as VrArmGuide
  participant Magnet as Aim cone
  participant Hand as MouseHand
  participant IK as Wrist IK
  participant Grab as TryGrab
  participant Home as PropHome
  participant Prop as Rigidbody

  You->>Guide: left or right click
  Guide->>Magnet: PointerProp()
  Magnet-->>Guide: Grabbable + body, or nothing
  Guide->>Guide: PointInReach from folding shoulder
  Guide->>Hand: phase = Reaching, stick glove to the prop
  loop every physics step
    Hand->>IK: SmoothDamp palm toward grab point
    IK->>IK: fold / squat if the arm is short
  end
  Hand->>Grab: palm close enough
  Grab->>Home: Grabbed — unpark if it was locked
  Grab->>Prop: stop, kinematic, HeldProp layer, ignore her body
  Grab->>Prop: pull into palm (~0.12 s)
  Hand->>Hand: phase = Carrying
```

The pointer already chose the prop. `TryGrab` does not re-search and pick up the neighbour.

---

## What “holding” actually is

```mermaid
flowchart TB
  Grab["TryGrab"] --> Unpark["PropHome.Take<br/>if parked or still gliding, make it dynamic first"]
  Unpark --> Snap["Snapshot interpolation, collision, kinematic, layers"]
  Snap --> Stop["Kill velocity"]
  Stop --> Kin["isKinematic = true"]
  Kin --> Ignore["IgnoreCollision vs her body + excludeLayers"]
  Ignore --> Layer["Every child → layer HeldProp"]
  Layer --> Pull["TickHeldFollow: lerp into the palm, then stick"]

  Layer -.-> Cam["Follow camera boom ignores HeldProp"]
```

Why the layer: a pan rides ~40 cm off her chest, inside the camera boom. Without `HeldProp`, the boom thinks the pan is a wall and slams into the back of her head.

The prop still has colliders. It still bumps the room. It just stops counting as scenery the camera has to see past.

Palm seat:

- Built from knuckle bones each frame, not from the wrist joint.
- Offset is palm space: thumb, out of the palm (~2 cm), toward the fingers.
- The object’s **bounds centre** sits there, not its pivot, so a wonky pivot does not float it.
- It stays **upright**. A carrot does not roll onto its side in her hand.

While either hand is grabbing or latched, the walk-arm animator (`RoboticArmAnimator`) switches off so it does not fight the reach.

---

## Putting it back

Home is the pose the prop had at play start, stored **parent-local**. Move the hideout root and every shelf moves with it.

```mermaid
flowchart TB
  Drop["DropSlot"] --> Restore["Restore kinematic / layers / collisions"]
  Restore --> LetGo["PropHome.LetGo"]
  LetGo --> Q{"Counted, and within snapRadius 0.35 m?"}
  Q -->|yes| Settle["Kinematic. Glide every metre home. ~0.3 s. Smoothstep."]
  Q -->|no| Physics["Stays dynamic. Falls."]
  Settle --> Lock["Locked: kinematic, at home, nobody holding it"]
  Lock --> Count["PropTidyHud.Refresh"]
  Physics --> Count
```

Gold on the ghost is not “how close.” It is “would a click put this away right now?”

```mermaid
flowchart LR
  subgraph ghost["Destination ghost"]
    Off["Off — she is not carrying it, or it is already home"]
    Blue["Blue — carrying, but she cannot put it away from here"]
    Gold["Gold — Placeable: in snap radius, or the shelf is inside her reach"]
  end

  Carry["Carrying"] --> Blue
  Blue --> Gold
  Gold --> Click["Click = Placing"]
  Click --> Snap["Let go inside snap = the glide"]
```

Two ways home, same question:

1. Walk in, let go inside the snap radius, it glides.
2. Click while `Placeable` — the hand carries it to the shelf, then lets go.

Tab still shows the shelf from across the room. Without Tab, the ghost only comes up once putting it away would work, so a grab in the doorway does not light a shelf she cannot get to.

Tour leaves a few named dolls with no shelf. They can be picked up. They never get a ghost, never snap, never count as tidy.

---

## Hover, suppress, speed cap

```mermaid
flowchart TB
  PalmL["Left palm sphere"] --> Hover["Grabbable.SetHover"]
  PalmR["Right palm sphere"] --> Hover
  Pointer["Pointer pick"] --> Hover
  Hover --> Fade["Emission fade 0.18 s"]
  Fade --> Style["PropReturnStyle.hoverColor × hoverPulse"]

  Bowl["GrabSuppressVolume"] -->|AddSuppress| Block["CanSelect = false"]
  Block --> Hover
```

A wok can hide the food sitting in it from the palm, so you pick up the wok, not the trout inside it. The host itself stays selectable.

A physics pop cannot yeet a jar. `Grabbable` clamps linear and spin speed every physics step.

---

## The tidy number

```mermaid
flowchart LR
  Homes["Every PropHome in the room"] --> Filter{"Counted?"}
  Filter -->|"scenery (kinematic furniture)"| Skip["Skip"]
  Filter -->|"Tour free-roam"| Skip
  Filter -->|"no Grabbable"| Skip
  Filter --> Settled{"Locked?"}
  Settled -->|yes| N["settled"]
  Settled -->|no| M["still out"]
  N --> HUD["Hud props.tidy"]
  M --> Seek["Tab seek glow, nearest 40"]
```

Coming to rest near a shelf does **not** count. After Start half the room is still within a few centimetres and the sleep flag flickers as neighbours bump. Settled means **parked at home after the snap glide**.

The HUD polls four times a second and only re-renders when the number moves.

---

## Who writes, who reads

```mermaid
flowchart TB
  subgraph writes["Writes the prop"]
    Guide["VrArmGuide.TickHeldFollow<br/>while carried"]
    Home["PropHome.FixedUpdate<br/>while gliding"]
    PhysX["PhysX<br/>while free"]
  end

  subgraph never["Never writes the prop"]
    Glow["PropTidyGlow — DrawMesh only"]
    Hud["PropTidyHud — counts"]
    Marker["Grabbable — emission + speed cap"]
    Style["PropReturnStyle — numbers"]
  end

  Guide -->|"one hand, one slot"| RB["Rigidbody"]
  Home -->|"after drop, near home"| RB
  PhysX -->|"nobody holding, not settling"| RB
```

Three owners, never at once: the hand, the glide, or the physics world.

`PropHome.PlacementTest` is a function pointer `VrArmGuide` installs. The prop asks “could her arm get this shelf from here?” without holding a reference to the rig. 121 props do not each point at the character.

---

## Data on the wire

What actually moves between modules when you pick up a jar.

```mermaid
flowchart LR
  Click["Mouse button / trigger"] --> Guide["VrArmGuide"]
  CamState["CinemaState<br/>origin + heading"] -.-> Guide
  Guide --> Cursor["aim, aimBody, aimBeyond L/R"]
  Cursor --> Phase["MouseHand.phase"]
  Phase --> Goal["IK target on Ghost"]
  Goal --> Wrist["Physical wrist follows"]
  Wrist --> Held["HeldItem.rb"]
  Held --> Flag["PropHome._carried"]
  Flag --> Ghost["GhostWanted / Placeable"]
  Ghost --> Draw["DrawMesh at home"]
  Held --> Layer["HeldProp"]
  Layer -.-> Boom["Deoccluder mask"]
  Flag --> Tidy["settled / total"]
  Tidy --> React["Globals.props"]
```

| Packet | From | To | What it is |
|--------|------|----|------------|
| `CinemaState` | Follow camera | Hands, walk, headset | Where the lens is. Read only. |
| `CursorProbe` | Aim cone | Click / dots | Which prop, how far past reach. |
| `MouseHand.phase` | Click | IK + TryGrab | Idle / Reaching / Carrying / Placing. |
| `HeldItem` | TryGrab | TickHeldFollow | The rigidbody, the wrist, the layer snapshot. |
| `_carried` | Grabbed / Released | Ghost, count, glide | A hand is on this, or not. |
| `Placeable` | PropHome + reach test | Ghost gold, click-to-place | Would putting it away work *right now*. |
| `props.tidy` | PropTidyHud | React HUD | `{ settled, total }`. |

---

## How a thing becomes pick-up-able

```mermaid
flowchart TB
  FBX["Hideout FBX"] --> Split["HideoutMeshSplit"]
  Split --> Rules["HideoutPieceRules"]
  Rules -->|clutter, big enough| Add["Add Rigidbody + Grabbable"]
  Rules -->|wall / scenery| Solid["Collider, no grab"]
  Add --> Awake["Grabbable.Awake"]
  Awake --> Ensure["PropHome.Ensure — snapshot local pose"]
  Wok["NanachefPropSet wok + foods"] --> Add
```

Furniture can still have a leftover `Grabbable` from the split. `PropHome` calls those **scenery** if the body was kinematic at Awake, and the tidy counter ignores them.

---

## Files, if you want to open them

| File | Open this when you want to… |
|------|-----------------------------|
| `Assets/Scripts/VrArmGuide.cs` | Change reach, click, latch, palm, magnet. |
| `Assets/Scripts/Kitchen/Grabbable.cs` | Change the marker, hover, speed cap, `HeldProp`. |
| `Assets/Scripts/Kitchen/PropHome.cs` | Change home, glide, gold cue, what “settled” means. |
| `Assets/Scripts/Kitchen/PropReturnStyle.cs` | Change colours, snap radius, glide time. |
| `Assets/Scripts/Kitchen/PropTidyGlow.cs` | Change Tab, ghost drawing. |
| `Assets/Scripts/Kitchen/PropTidyHud.cs` | Change the count. |
| `Assets/Scripts/Kitchen/GrabSuppressVolume.cs` | Stop nested props stealing the grab. |
| `Assets/Scripts/PointerDotCursor.cs` | Change the pair of dots. |
| `Assets/Scripts/VrMouseHandPolicy.cs` | Change aim scoring / palm-on-surface. |
| `react/src/hud/copy.ts` | Change the words “V → click / Pick up”. |

---

## Open the graph

- **Interactive:** [graph.html](graph.html) — switch to **Pickup**, press **Play a pickup**.
- **Code files in Vizual:** [vizual.md](vizual.md) — root `Assets/Scripts`, expand `Kitchen` and `VrArmGuide.cs`.
