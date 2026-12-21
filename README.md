# A Monkey Primer on Counterfactual Reality

**A plain-English field guide to the Atlas / Platonic `TLPQ` framework — what it is, how it works, what survived hardware falsification, what broke, and what it is NOT.**

Written for curious non-specialists, writers, engineers outside machine learning, and skeptical technical reviewers who want a clear answer to *"what are you actually building?"* without hype, jargon walls, or fake math.

---

## The 60-Second Summary

Most modern AI systems flatten everything — words, speech, vision, exact memory, arithmetic, and personal knowledge — into one giant static weight file built on top of a flat 2D token grid. When a new model drops, you throw your adapters away and start over; when a model retries a task, it can overwrite working answers with garbage; when a sensory channel degrades, collapsed representations smear out the contrast that would have saved it.

This research program takes the opposite engineering posture:

1. **Start from `S = 0` (Assume Crap):** Credit classical pre-1999 math first, test every idea against the strongest simple baseline on real hardware (`glass`), log every failure permanently as a **nogood**, and keep only what survives (**Thank → Break → Rebuild**).
2. **Never flatten prematurely (`TLPQ`):** Keep **Time**, **Layer**, **Perspective**, and **Quotient** distinct — and log residuals so operations stay reversible about `=`.
3. **Put every sub-problem at its measured empirical knee:** Replace the false binary of *"Dense vs. MoE"* with a replaceable base chassis (**Molt & Bolt**), KB-scale ephemeral operators (**Planck / Flea / Ant**), architecture-specific precision knees (`3–4 bit` on pure Transformers/VAEs/DiTs vs. `FP8` on hybrid linear-RNN layers), and deterministic external compute (**Verified Ledger**).
4. **Match the control regime to observability:** Use a discrete one-way **Monkey Ratchet (`M80`)** where seams are cheap to check, a deformable outer-shell **Monkey Ball (`M81`)** around deep dense cores or black-box APIs, and monotonic **commit-or-keep (`M49`)** so verified work never regresses.

---

## Chapter Map

| # | Chapter | What You Will Learn |
|---|---|---|
| **00** | [How to Read This Primer & The Monkey Filter](docs/00_HOW_TO_READ_AND_THE_MONKEY_FILTER.md) | `Assume Crap (S=0)`, `Thank -> Break -> Rebuild`, Belnap 4-state logic (`00/10/01/11`), the WTAF Boundary (`M39`), and the human–AI–glass division of labor. |
| **01** | [The Black Empty Room](docs/01_THE_BLACK_EMPTY_ROOM.md) | The founding thought experiment (*"I am here -> I will be there -> I was there -> I was here, where might I go?"*), why flat 2D dictionaries lose perspective, thick lexical intersection, and apparent-time calibration poles. |
| **02** | [TLPQ & The Small-Integer Ladder](docs/02_TLPQ_AND_THE_SMALL_INTEGER_LADDER.md) | Time, Layer, Perspective, Quotient; reversibility via logged residuals; and the structural roles of `1 -> 2 -> 3 -> 4 -> 5`. |
| **03** | [Molt & Bolt, Finding Knees, and Beyond MoE vs. Dense](docs/03_MOLT_AND_BOLT_KNEES_AND_BEYOND_MOE_VS_DENSE.md) | Shedding base models without losing your Bullion; Planck/Flea/Ant & INT4/FP8/radial knees; why "Dense vs. MoE" misses the real architecture question. |
| **04** | [Monkey Ball Ratchet & Monkey Ratchet Ball](docs/04_MONKEY_BALL_RATCHET_AND_MONKEY_RATCHET_BALL.md) | Inside-out discrete ratchets (`M80`) vs. outside-in deformable apertures (`M81`), why flipping the word order flips the architecture, 2×2 opposite-polarity twins (`M83`), and causal DDB pop. |
| **05** | [Multi-Spectral Stacking, Texture & The MicroLED Analogy](docs/05_MULTI_SPECTRAL_STACKING_AND_TEXTURE.md) | Astronomy spectral stacking, clinical speech/sign texture loss, the 6-slot `(3+1+2)` MicroLED microkernel, honest QAT wins vs. post-hoc kills, and biological connectome nullspace grounding. |
| **06** | [The Complete Seven-Layer Conceptual Framework](docs/06_THE_SEVEN_LAYER_FRAMEWORK.md) | All seven layers (`L0–L6`) on one page with a full architecture diagram and a Verified vs. Falsified vs. Open scorecard. |
| **07** | [Plain-English Glossary & Anti-Math-Washing Guide](docs/07_PLAIN_ENGLISH_GLOSSARY.md) | Alphabetical dictionary giving every term's plain meaning, classical pre-1999 anchor, and explicit "What it is NOT" boundary. |

---

## Choose Your Reading Path

- **Writer, philosopher, or curious friend (15 min):** Read `00` → `01` → `02` → `05` → `07`.
- **Software or systems engineer (15 min):** Read `00` → `03` → `04` → `06` → `07`.
- **Skeptical ML researcher (10 min):** Start at [06. The Complete Seven-Layer Conceptual Framework](docs/06_THE_SEVEN_LAYER_FRAMEWORK.md#verified-vs-falsified-vs-open-scorecard), inspect [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md), and audit the boundaries in [07. Plain-English Glossary](docs/07_PLAIN_ENGLISH_GLOSSARY.md).

---

## Integrity, Attribution & Epistemic Boundaries

- **Epistemic contract:** `certifies_zero_unknowns = false`. Every empirical claim cites exact regimes where it held and exact regimes where it broke.
- **Blind-seal hygiene:** Active blind studies (including `EXPERIMENT_3H` empirical evaluations and blind human/clinical/frontier benchmark vaults) remain strictly sealed; **zero sealed outcomes are disclosed in this repository**.
- **Classical credit:** Full upstream citations live in [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md) and at the point of use.
- **Deterministic self-check:** Verify all internal links, manifest entries, blind-seal guards, style lints, and file hashes locally with zero external dependencies:

```sh
python3 -B scripts/verify_primer.py
```

## License

Licensed under **`LicenseRef-MITNC-1.0`** (MIT + NO CLAUDE License). See [LICENSE](LICENSE) for full terms.
