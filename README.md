# NEXCORE

**A 2D Top-Down Survival Horror Game**

NexCore is a two-part survival horror game set in a city devastated by an experimental energy incident. Explore abandoned locations, collect supplies, fight infected creatures and uncover the truth behind the mysterious Core.

## About the Project

The game follows an ordinary protagonist trying to survive after a catastrophic experiment affects a nearby city.

The experiment released a combination of radiation-like exposure and unknown energy, causing unusual changes in living organisms.

The story is divided into two parts:

| Part | Title | Main Objective | Technology |
|---|---|---|---|
| 01 | The Incident | Survive the city and reach the factory | Python + pygame-ce |
| 02 | The Final Core | Destroy the Core and end the experiment | C++ + SDL3 |

## Gameplay

NexCore focuses on survival, exploration and combat.

Main gameplay features:

- Top-down movement and exploration.
- Combat and enemy encounters.
- Resource and ammunition management.
- Inventory and item collection.
- Flashlight and lighting mechanics.
- Environmental interaction and puzzles.
- Abandoned locations to explore.
- Story progression through environmental clues and research records.

## Enemy Types

| Enemy | Description |
|---|---|
| Infected | Former humans affected by the Core incident. |
| Runners | Faster and more aggressive infected. |
| Brutes | Heavily altered and more durable infected. |
| Altered Scientists | Former researchers who retain some intelligence and use laboratory equipment and chemical-based attacks. |

## Story

### Part 1: The Incident

The protagonist is travelling through an almost empty city when the bus encounters a wrecked vehicle blocking the road.

Left alone, the protagonist must explore the city, find shelter and survive increasingly dangerous encounters.

An emergency radio transmission eventually points towards a facility in the northern part of the city.

The journey leads through residential, commercial and industrial districts before reaching the factory.

**Main objective:** Reach the factory.

### Part 2: The Final Core

The story continues inside the factory and its research facility.

The protagonist discovers more about the experiment and encounters altered scientists who were exposed to the Core.

To reach the Core, the player must disable its power infrastructure, survive the facility and destroy the central structure.

**Main objective:** Destroy the Core.

## Development Roadmap

### Game 01: The Incident
- [x] Main menu UI
- [x] Settings UI
- [ ] Player and gameplay systems
- [ ] Map and environment
- [ ] Lighting system
- [ ] Inventory and survival mechanics
- [ ] Enemy AI
- [ ] Combat system
- [ ] Story implementation
- [ ] Factory finale

### Game 02: The Final Core
- [ ] Research facility environment
- [ ] Altered scientist enemies
- [ ] Core power infrastructure
- [ ] Environmental puzzles
- [ ] Advanced combat encounters
- [ ] Final Core encounter
- [ ] Ending

*Development status may change as the project progresses.*

## Technology

### Game 01
- Python
- pygame-ce
- Tiled Map Editor
- Figma for UI design

### Game 02
- C++
- SDL3

## Project Structure

Current planned structure:

```text
NexCore/
│
├── Assets/
│   ├── Images/
│   ├── Audio/
│   ├── Fonts/
│   └── Maps/
│
├── Scripts/
│   ├── Player.py
│   ├── Entity.py
│   ├── Button.py
│   └── Input.py
│
├── States/
│   ├── Menu.py
│   ├── Game.py
│   └── Settings.py
│
├── Docs/
│
├── Main.py
└── README.md
```

*The structure is subject to change during development.*

## Project Goals

NexCore aims to deliver:

- An atmospheric survival horror experience.
- Interesting exploration and combat.
- Meaningful resource management.
- A connected two-part storyline.
- A complete first game with room for expansion in the second.

---

**NEXCORE**  
*The experiment was never supposed to happen.*

* © Meeran (ARR)