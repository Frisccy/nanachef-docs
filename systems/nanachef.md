# The whole game, as a map

Nanachi is a small chef. You are not her. You stand behind her, walk her, look over her shoulder, and send her hands.

The hideout is already a room somebody tidied. Play knocks it over. Putting it back, cooking in the wok, and looking after her body are the game.

This page is the **map of maps**. Pickup has its own chapter: [pickup.md](pickup.md). Open the clickable version: [graph.html](graph.html).

---

## What you actually do

```mermaid
flowchart LR
  You["You"] --> Menu["Start / pause / settings"]
  Menu --> Wake["She gets off the bed"]
  Wake --> Live["Walk, look, reach"]
  Live --> Pick["Pick things up"]
  Pick --> Tidy["Put them home"]
  Pick --> Cook["Cook in the wok"]
  Live --> Sleep["Sleep through the door"]
```

That is the loop. Everything else is how her body, the camera, and the HUD keep up.

---

## The big pieces

```mermaid
flowchart TB
  subgraph you["You"]
    Hands["Mouse / pad / headset"]
  end

  subgraph shell["Shell"]
    Menu["MenuPause + Hud"]
    Input["GameplayInput + NanachefInput"]
  end

  subgraph body["Her body"]
    Ball["SphereMover — the walk ball"]
    Ghost["Ghost_Rig — the pose she wants"]
    Phys["Physical_Rig — the body you see"]
    Face["FacialIdle — blinks and looks"]
  end

  subgraph eyes["What you see"]
    Cam["NanachiFollowCamera"]
    Brain["CinemachineBrain"]
    XR["Headset mirror"]
  end

  subgraph arms["Her hands"]
    Guide["VrArmGuide"]
    Gloves["Gloves + wrist IK"]
    Pickup["Pickup — see pickup.md"]
  end

  subgraph room["The hideout"]
    Props["Grabbable props"]
    Home["PropHome — where each one lives"]
    Cook["Wok / burner / food"]
    Sleep["SleepDoor + WakeFromBed"]
  end

  Hands --> Menu
  Hands --> Input
  Input --> Ball
  Menu -.->|pauses walk| Input

  Ball --> Ghost
  Ghost --> Phys
  Guide --> Gloves
  Gloves --> Ghost
  Guide --> Pickup
  Pickup --> Props
  Pickup --> Home

  Cam --> Brain
  Brain --> Main["Main Camera"]
  Main -.-> Guide
  Main -.-> Ball
  XR -.->|reads cinema| Cam

  Sleep --> Wake
  Wake -.->|freezes then drops the room| Props
  Cook --> Props
```

Solid arrows **drive**. Dotted arrows **read**.

---

## Who owns what

One rule keeps this from fighting itself: **each moving thing has one writer.**

```mermaid
flowchart LR
  subgraph writers["Only these write"]
    Brain["CinemachineBrain<br/>writes Main Camera"]
    Cam["NanachiFollowCamera<br/>picks the shot"]
    Ball["SphereMover<br/>writes the walk ball"]
    Guide["VrArmGuide<br/>writes gloves, latch, grab"]
    Home["PropHome<br/>writes a prop going home"]
  end

  subgraph readers["These only read"]
    Mirror["Headset camera"]
    Walk["WASD facing"]
    Gloves["Glove parent space"]
    Face["Eyes looking at a hand"]
  end

  Brain --> readers
```

If two scripts both move the camera, the shot shakes. If two scripts both move a prop, it teleports. Pickup is careful about this: the hand owns the prop while she holds it, the shelf owns it the moment she lets go near home.

---

## A session, in order

```mermaid
sequenceDiagram
  actor You
  participant Menu as Menu / HUD
  participant Wake as WakeFromBed
  participant Walk as SphereMover
  participant Cam as Follow camera
  participant Hands as VrArmGuide
  participant Room as Props + PropHome

  You->>Menu: Start
  Menu->>Wake: play phase
  Wake->>Room: freeze the hideout, then drop it
  You->>Walk: WASD / stick — she stands
  You->>Cam: mouse looks, V for close shot
  You->>Hands: click / grip / pinch
  Hands->>Room: take, carry, put back
  Room->>Menu: tidy count
```

---

## The modules, in plain words

| Module | What it is | Lives in |
|--------|------------|----------|
| **Menu / HUD** | Start screen, pause, hints and tidy numbers. The menu, HUD and conversations share the saved [English or Japanese choice](../index.html#talk). Drawn in React, parked in front of the cinema camera so a headset can see it. | `Hud.cs`, `react/` |
| **Wake / sleep** | She starts on the bed. The room is frozen until you ask her to move. Sleeping through the door puts her back. | `WakeFromBed.cs`, `SleepDoor.cs` |
| **Walk** | A ball on the floor. She faces the lens, not the travel. Run is Shift / stick-click. | `SphereMover.cs`, `GameplayInput.cs` |
| **Camera** | In the hideout, **V** eases onto her right shoulder. On land the wheel zooms. Flight shake moves and rolls the shot after steering. The headset copies that cinema, then adds your own look. | `NanachiFollowCamera.cs`, `LandCameraZoom.cs`, `CinemaFlightShake.cs` |
| **Body** | Invisible pose (Ghost) + visible ragdoll (Physical). Muscles chase the pose. A long [free fall](../index.html#roll) hands the landing measurement from the ball to the hips. | FrostPunch ragdoll + `DynamicPoseSyncer` |
| **Hands** | Gloves in camera space. Latch drags her wrist from where it is — it does not snap. Click sends a hand to a prop. | `VrArmGuide.cs` |
| **Pickup** | Marker on a thing, home pose, gold hover, blue/gold ghost, glide back to the shelf. | [pickup.md](pickup.md) |
| **Cook** | Burner heats a pot. Food inside the pot browns. Heat is “is it in the volume?”, not parenting. | `StoveBurner`, `CookingPot`, `Cookable` |
| **Face** | Blinks, tiny expressions, looks at a moving hand. | `FacialIdle.cs`, `VrHandGaze.cs`, `HeadGaze.cs` |
| **Look** | Nearby [creature coats](../index.html#mobs) switch from shells to individual tufts. Imported Nanachi has Off, On and Enlarged fur settings. | `CreatureCoats.cs`, `NanachiCards.cs`, `CharacterOutfit.cs` |
| **Land animals** | The land aims for [20 regular herds and four extra bowl herds](../index.html#mobs). A moving animal leaves a [steam wake](../index.html#mist). A [settled body](../index.html#items) sleeps until disturbed. | `MobHerds.cs`, `GobletSteamFlow.cs`, `MobCorpse.cs` |
| **Flight** | Flocks follow sites and react to the [wind](../index.html#sky). On the [reins](../index.html#flyers), camera pitch sets the climb or dive and terrain ahead limits descent. | `FlyerFlock.cs`, `Flyer.cs`, `FlyerMath.cs` |
| **Dialogue** | Speakers and party banter cache parsed scripts until the [language changes](../index.html#talk). The editor also checks the original and translated text for edits. | `Talker.cs`, `PartyBanter.cs`, `ConvoLocale.cs` |

---

## Input in the hideout

The diagram below covers the hideout. On land, **V** holds hands, **Tab** shows the radar and controls, and **1 / 2 / 3** select empty hands, rope and bow. See the [land controls](../index.html#controls) for the other modes.

```mermaid
flowchart TB
  subgraph desk["Desktop"]
    WASD["WASD walk"]
    Mouse["Mouse look"]
    V["V — close shot + gloves"]
    Click["Click — her matching hand"]
    Tab["Tab — where is the mess"]
    Menu_Key["Enter — menu over the room"]
  end

  subgraph vr["Headset"]
    Stick["Stick walk"]
    Grip["Grip / pinch — latch"]
    Trig["Trigger — grab if a real controller"]
  end

  WASD --> Ball["SphereMover"]
  Stick --> Ball
  Mouse --> Cam["Follow camera"]
  V --> Guide["VrArmGuide"]
  Click --> Guide
  Grip --> Guide
  Trig --> Guide
  Tab --> Glow["PropTidyGlow"]
  Menu_Key --> Menu["MenuPause"]
```

Pickup controls in full: [pickup.md](pickup.md#how-you-pick-something-up).

---

## The scene, roughly

```mermaid
flowchart TB
  Scene["SampleScene"]
  Scene --> Main["Main Camera — cinema, XR off"]
  Scene --> Shots["CinemaShots — FollowCam + VrSeat"]
  Scene --> XR["XR Origin — headset camera, XR on"]
  Scene --> Root["L4_S_RobotRoot"]
  Scene --> Kit["Kitchen + hideout props"]

  Root --> Ball["MoverSphere"]
  Root --> Phys["Physical_Rig — visible"]
  Root --> Ghost["Ghost_Rig — invisible pose"]
  Root --> Track["VrTrackingRoot — gloves and IK"]
```

Hard rules that belong on this map:

- Do not parent cinema shots under Main Camera.
- Do not parent XR tracking under her Chest (the scale explodes).
- Do not put Unity’s stock grab component on her wrists. Latch is `VrArmGuide`.
- A thing in her hand is on layer `HeldProp`, so the camera boom does not treat the pan as a wall.

---

## Data that hops between modules

This is the traffic the interactive graph animates.

```mermaid
flowchart LR
  Wish["Move wish"] --> Ball["Walk ball pose"]
  Ball --> GhostPose["Ghost pose"]
  GhostPose --> PhysPose["Physical body"]

  Look["Look rate"] --> Shot["Live cinema shot"]
  Shot --> Cinema["CinemaState"]
  Cinema -.-> Headset["Headset rig"]
  Cinema -.-> WalkFacing["Walk facing"]
  Cinema -.-> GloveSpace["Glove parent"]

  Pointer["Pointer / grip"] --> Guide["VrArmGuide"]
  Guide --> Wrist["Wrist IK goal"]
  Guide --> Held["Held rigidbody"]
  Held --> Home["PropHome carried / settle"]
  Home --> Tidy["Tidy count → HUD"]
```

`CinemaState` is the camera’s public note to everyone else: where the boom is, which way it faces, whether the close shot is live. Hands and walk **read** it. They never write the camera.

---

## Where to go next

1. **[pickup.md](pickup.md)** — the first system drawn in full.
2. **[graph.html](graph.html)** — click a node, play a pickup.
3. **[vizual.md](vizual.md)** — file/class graph of the real scripts.
4. `_temp/architecture/Nanachef-Modules.md` — older, denser snapshot if you need every knob.
