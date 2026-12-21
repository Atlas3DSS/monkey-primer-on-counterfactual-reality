# 00. How to Read This Primer & The Monkey Filter

## Who This Book Is For

This primer explains a body of AI systems and mathematical-representation research in plain English. It was born out of an early-morning conversation with a sharp reader and writer who looked at a pile of dense technical notes and asked for a clear, patient explanation of what is actually going on underneath.

You do not need a machine-learning background to read this. Every invented nickname (*Monkey Filter*, *Molt & Bolt*, *Fleas*, *Monkey Ball Ratchet*, *Bullion*) is paired with:

1. **What it means in plain words.**
2. **Which established pre-1999 classical math or engineering idea it maps to.**
3. **What it is NOT** (explicit boundaries to stop metaphor from turning into fake math).

---

## The Working Method: "Assume Everything Is Crap" (`S = 0`)

Most people start with a hunch and hunt for evidence that confirms it. Our loop runs backward.

Every new idea — ours included — starts with prior status **`S = 0` (Assume Crap)**. Before an idea earns trust, it must survive a three-step cycle we call **Thank → Break → Rebuild** (`PVF-T`):

1. **Start by admitting you do not know.** You cannot even formulate the right question from a flat single-view assumption. First accept ignorance, then ask the question whose answer puts the real problem downstream — or reveals what is packed invisibly inside an apparently compact "truth."
2. **Thank prior art first.** Almost every structural shape we sketch in our heads already exists in classical mathematics, linguistics, physics, or engineering from decades or centuries ago (Shannon 1948, Reichenbach 1947, Landauer 1961, Belnap 1977, Stallman & Sussman 1977, Saltzman & Munhall 1989). Find the classical authors first and credit them explicitly.
3. **Try to break the idea on real hardware and real data.** Put it head-to-head against the strongest simple classical baseline, with zero LLM-as-a-judge grading. If the simple baseline wins, log the kill cleanly and stop.
4. **Rebuild only what survives — then try to break it again.** Whatever survives a real break becomes a building block. Every failure is equally valuable because it becomes a permanent **nogood** (a logged dead end we never waste compute revisiting).

---

## How the Human–Machine "Monkey Filter" Works

A recurring question from outside readers is how a single human and AI coding agents produce formal experiments at high speed without drifting into hallucinated nonsense.

The division of labor is strict:

| Role | What They Own | Hard Limit |
|---|---|---|
| **Human Operator ("Monkey")** | Spatial/geometric intuition, rejecting flat assumptions, spotting texture loss, calling feasibility vetoes, deciding which questions matter | Never trusted as proof without glass/hardware verification; stays strictly blind to active blind tests |
| **AI Collaborator ("Monkey Filter")** | Pulling exact classical pre-1999 math, translating colloquial shapes into formal predicates, writing deterministic tests, running GPU falsification sweeps, pushing back on ungrounded claims | Never allowed to flatter, math-wash, grade its own work with another LLM, or overwrite verified states with degraded retries |
| **Deterministic Verifier ("Glass")** | Exact byte hashes (`SHA-256`), unit tests, mathematical invariants, hardware measurements, zero-LLM-judge benchmarks | The only authority allowed to promote a hypothesis past `S = 0` |

Two built-in circuit breakers keep this partnership honest:

- **The WTAF Boundary (`M39`):** An explicit feasibility veto ("is this actually viable, or insane non-viable territory?"). When triggered, the collaborator must test physical/mathematical feasibility immediately and reject impossible ideas outright rather than politely going along.
- **Four-State Epistemic Logic (Belnap 1977):** Real systems do not live in naive True/False booleans. Every check outputs a **2-bit state**:
  - `11` — **Both / Match:** independent perspectives agree (verified overlap).
  - `10` — **True-Only / One-Sided:** one lens sees signal, the other does not (contrast or directional texture).
  - `01` — **False-Only / Refuted:** deterministic failure or localized counterexample.
  - `00` — **Neither / Disjoint / Unknown:** missing data, out-of-vocabulary, or unmeasured seam (never silently coerced to `False` or `True`).

No claim in this primer certifies zero unknowns (`certifies_zero_unknowns = false`). Where an experiment succeeded, we show the exact regime where it won. Where it broke or remains untested, we state that plainly.

---

## Reading Order

- **Start with the intuition:** [01. The Black Empty Room](01_THE_BLACK_EMPTY_ROOM.md) → [02. TLPQ & The Small-Integer Ladder](02_TLPQ_AND_THE_SMALL_INTEGER_LADDER.md).
- **Move to the engineering payoff:** [03. Molt & Bolt, Knees, and Beyond MoE vs. Dense](03_MOLT_AND_BOLT_KNEES_AND_BEYOND_MOE_VS_DENSE.md) → [04. Monkey Ball Ratchet & Monkey Ratchet Ball](04_MONKEY_BALL_RATCHET_AND_MONKEY_RATCHET_BALL.md).
- **See why language and perception need multiple flat charts:** [05. Multi-Spectral Stacking & Texture](05_MULTI_SPECTRAL_STACKING_AND_TEXTURE.md).
- **See the entire machine on one page:** [06. The Complete Seven-Layer Framework](06_THE_SEVEN_LAYER_FRAMEWORK.md) + [07. Plain-English Glossary](07_PLAIN_ENGLISH_GLOSSARY.md).
