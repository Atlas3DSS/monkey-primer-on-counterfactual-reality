# 04. Monkey Ball Ratchet & Monkey Ratchet Ball

These two names sound playful, and flipping the last two words completely flips the system architecture. Both are built from two concrete regime duals separated by an empirical cost-and-observability knee.

---

## First: The Two Base Halves

### 1. Monkey Ratchet (`M80` — Inside-Out / Discrete / Monotonic)

Built for **small, observable, indexed systems** (sparse microkernels, 2D factored lookup trays, deterministic verification loops) where checking seams directly is cheaper than guessing.

- **Indexed 2D Tray (`M76`, "China Typewriter" / MingKwai, Lin Yutang 1947):** Factored multi-key lookup rather than blind linear scans.
- **Phase-Precessing Rolling Window:** Sweeps across the tray while shifting phase across rounds so periodic blind spots never stay hidden.
- **Discrete 3-to-5-Step Bidirectional Zoom:**
  - *Microscope inward:* clicks down to inspect a single failing seam or contradiction (`coarse -> mid -> fine -> sub-feature -> atomic`).
  - *Inverted Telescope outward:* clicks up from a single datum to gather faint global context (`atomic -> local chart -> family -> global manifold`).
- **One-Way Commit-or-Keep (`M49`):** A candidate state `s'` replaces the certified head `s_t` **if and only if** every hard invariant still passes AND the target metric strictly improves. Degraded, truncated, or broken retries are rejected automatically — verified work can never be overwritten with garbage. Dead branches are locked out permanently as **nogoods** (Stallman & Sussman 1977; Marques-Silva & Sakallah 1999).

### 2. Monkey Ball (`M81` — Outside-In / Continuous / Deformable-Envelope)

Built for **deep dense models (30B+ parameters, 50+ layers) or opaque black-box APIs** where internal telemetry is either unavailable ("white hole" emitting unconstrained text from the center) or stepping deterministically through every internal layer costs far more compute than bounded guessing.

- Instead of micromanaging every hidden layer inside the dense core, you surround the core with **nested outer constraint shells whose pass-through apertures deform dynamically** — shaping what enters the model and filtering/verifying what exits.

---

## Why Composition Order Matters

Flipping the word order flips **which mechanism wraps which**:

```text
  MONKEY BALL RATCHET                         MONKEY RATCHET BALL
  (Ratchet OUTSIDE, Ball INSIDE)              (Ball OUTSIDE, Ratchet INSIDE)

  ┌─────────────────────────────┐             ╭─────────────────────────────╮
  │  MONOTONIC RATCHET (M49)    │             │  ADAPTIVE BALL SHELL (M81)  │
  │  one-way cage & commit gate │             │  scoping, budget & handoff  │
  │   ╭─────────────────────╮   │             │   ┌─────────────────────┐   │
  │   │  MONKEY BALL (M81)  │   │             │   │ MONKEY RATCHET (M80)│   │
  │   │  deformable shell   │   │             │   │ exact discrete zoom │   │
  │   │   [ Dense / API ]   │   │             │   │ + commit-or-keep    │   │
  │   ╰─────────────────────╯   │             │   └─────────────────────┘   │
  └─────────────────────────────┘             ╰─────────────────────────────╯
```

### 1. Monkey Ball Ratchet *(Ratcheting the Ball from the Outside)*

- **What it IS:** A large dense or black-box model guesses freely *inside* nested deformable outer apertures (Monkey Ball), while the **outer aperture updates and accepted outputs are one-way ratcheted**. A tighter constraint shell or new candidate only commits if every hard invariant still holds and the verified objective strictly improves; failed trajectories are logged permanently as nogoods.
- **What it is NOT:** It is NOT stepping inside the dense model's hidden layers, NOT retraining the model's weights, and NOT literal Riemannian geometry of spheres. The core still guesses; only the outer cage and commit gate are strictly monotonic.

### 2. Monkey Ratchet Ball *(Wrapping a Discrete Ratchet Inside a Bounded Ball)*

- **What it IS:** A fine-grained discrete Monkey Ratchet (indexed tray + multi-resolution zoom + exact commit-or-keep) running *inside* an adaptive outer Monkey Ball envelope. The outer shell bounds compute budget, safety walls, and working scope, and triggers a clean hysteresis switch (**Schmitt-trigger polarity flip**) across the crossover knee when a problem becomes too deep for fine-grained ratcheting.
- **What it is NOT:** It is NOT letting fuzzy guessing override verified deterministic invariants, NOT turning exact commit-or-keep into vague heuristics, and NOT literal physical optics, orbital mechanics, or the video game.

### One-Line Rule of Thumb

- **Monkey Ball Ratchet** = *dense guesser inside, monotonic ratchet tightening the cage outside.*
- **Monkey Ratchet Ball** = *exact discrete ratchet inside, adaptive bounding shell scoping the workspace outside.*

---

## Companion Control Mechanisms

Two supporting mechanisms keep the ratchet and ball honest under live execution:

1. **Flea-Bitten Mirror Twin Darkly (`M83`):** When testing an important hypothesis, run a **mutually blind `2 × 2` adversarial matrix** crossing two opposing world priors against opposite-polarity sparse operators (`< 4 KB` fleas):
   - In **`W+`** *(the world we want to work)*: deploy **Nogood Fleas** to peel dead branches (`5 -> 4 -> 3 -> 2 -> 1`) via learned conflict clauses.
   - In **`W-`** *(the world we expect to fail)*: deploy **Greedy Fleas** to hunt for the sharpest cracks and counter-mechanisms.
   - Each blind cell emits **only nogoods, irresolvable tensions, and missing 1-bit observables** — zero premature conclusions.
2. **Causal 4-Lane Broadcast Delay Buffer (`DDB Op-Code Pop`):** While speculative work executes, a short causal delay buffer catches invalid op-codes or invariant violations and pops/repairs them bit-exact before bad state can contaminate downstream memory.
