# 05. Multi-Spectral Stacking, Texture & The MicroLED Analogy

## Why Text-Only Flattening Loses Texture

When an astronomer photographs a galaxy, taking one black-and-white picture throws away most of what is happening. Instead, astronomers capture **separate exposures in different spectra** — infrared, visible light, ultraviolet — aligned onto the exact same celestial coordinates and stacked (Fruchter & Hook 1997, 2002 *Drizzle*). Structures that are completely invisible in one band jump out sharply when two bands are compared against each other.

Language works the same way, and clinical speech-language pathology proved it long before neural networks existed (Wernicke 1874; Kay, Lesser & Coltheart 1992 *PALPA*; van der Merwe 1997; Hickok & Poeppel 2004, 2007; Pinto-Grau et al. 2020):

- Two words can **sound identical** and **spell differently** (*"pair"* vs. *"pear"* — phonetic `SAME`, orthographic `DIFF`).
- Two words can **spell identically** and **sound differently** (*"lead"* the metal vs. *"lead"* the verb — orthographic `SAME`, phonetic `DIFF`).
- Spoken language carries prosody, stress, pauses, and timing that disappear completely when transcribed into plain text.
- **Signed languages** (Supalla 1982; Schembri 2003; Bragg et al. 2019; Yin et al. 2021) encode 3D spatial relationships, trajectories, and **classifier predicates** directly through handshape, orientation, location, and movement simultaneously — a structure that collapses catastrophically when flattened into linear text glosses.

A clinical consultation with speech-language pathologist **Oz** brought this failure mode into sharp focus: when an AI pipeline collapses all of language into one flat text stream, we lose texture because distinctions encoded *between* modalities get erased before the model ever sees them.

---

## The 6-Slot `(3 + 1 + 2)` MicroLED Microkernel

Instead of forcing every sensory channel into one flat vector, our microkernel architecture keeps separate flat local charts aligned on a shared anchor:

```text
  Slot 1: EYES        (orthographic / visual-spatial flat chart)
  Slot 2: EARS        (phonetic / acoustic / prosodic flat chart)
  Slot 3: MOUTH/HANDS (articulatory motor & sign classifier flat chart)
               │
               ▼  co-registered via Belnap SAME / DIFF (00, 10, 01, 11)
  Slot 4: GLOBAL POINTER (minimal viable utterance / Area Spt anchor)
               │
               ▼  fractional quantization & polarization control
  Slot 5: FRACTIONAL BIT-LEVEL SCALE   (per-band precision budget)
  Slot 6: QUATERNION POLARIZATION &    (unit-quaternion phase +
          ARRAY-POSITION DIFFUSION      neighbor residual routing)
```

### Why the MicroLED Analogy Matters (Avoiding Bit Explosion)

When you compress numbers down to very few bits (`1.0–1.5` bits per weight), naive rounding hits a wall of quantization "fuzz." Giving every single number more bits explodes memory allocation.

MicroLED displays, subpixel rendering (Betrisey et al. 2000), $\Delta$-$\Sigma$ modulation (Inose, Yasuda & Murakami 1962), and Floyd–Steinberg error diffusion (1976) solve the exact same problem differently: instead of widening every pixel to 16 bits, they push the fractional quantization residual **spatially into the array position of neighboring sub-elements**.

In Slots 5–6:
- **Slot 5** tracks per-band fractional bit scale.
- **Slot 6** encodes unit-quaternion polarization across the blended subspace (Hamilton 1843; Hurwitz 1898; Stokes 1852) and routes fractional quantization excess across array positions instead of clipping it to dead noise.

---

## Honest Empirical Scorecard (What Survived and What Broke)

Under `S = 0` (Assume Crap), we tested this exact design head-to-head against single-band models, naive concatenation, unpolarized `3+1`, and published Quaternion Neural Networks (Parcollet et al. 2018, 2019) under noisy single-band lesioning (damaging one modality while keeping the others alive):

| Regime Tested | Result | Honest Verdict |
|---|---|---|
| **Multi-band vs. single-band** (`W9-6`) | **`99.4%`** vs. **`73.8%`** (`+25.6 pp`) | **SURVIVED:** Combining separate charts beats single-channel collapse by a wide margin. |
| **Post-hoc Slots 5–6** (`W9-6`, zero quantization-aware training) | `92.8%` vs. naive `98.8%` at `1.5 bpw`; unpolarized `3+1` (`9.74 KB`) won lesioning (`78.75%`) | **BROKE:** Bolting fractional/quaternion slots onto frozen post-hoc weights hurts. |
| **Fair STE-QAT `1.5 bpw` single-band lesion recovery** (`W9-6B`) | `full_6slot_microled_frac_quat_qat` (`15.4 KB`) placed **#1 (`84.73%`)** vs. naive (`82.50%`), unpolarized (`71.84%`), and Parcollet (`67.03%`, **`+56.25 pp`** on noisy Ears), with **#1 Fisher margin (`2.265`)** | **SURVIVED:** Under quantization-aware training, Slots 5–6 pay off sharply when a sensory band is damaged at `1.5 bpw`. |
| **Ultra-tight `1.0 bpw` clean** (`W9-6B`) | `full_6slot_qat` scored `82.97%` vs. `95.31%` baseline | **BROKE / BOUNDARY:** At `1.0 bpw` clean, extra phase/scale overhead costs accuracy. |

---

## Biological Grounding Check (Real Connectome Nullspace)

Does real biology actually separate task-relevant invariants from redundant high-dimensional motor/sensory channels?

We audited the real **MaleCNS v1.0** `49,000`-neuron *Drosophila* connectome (`W9-5`, `14/14` SHA-256 verified) using the classical **Uncontrolled Manifold (`UCM`)** Jacobian nullspace test (Saltzman & Munhall 1989; Scholz & Schöner 1999):

- Descending motor-to-auditory feedback (`motor_dn -> JO`) is **`86.0% / 76.9%` inhibitory by weight**; local `AMMC/WED/VPO -> JO` feedback is **`98.6% / 99.4%` inhibitory** (active reafference suppression, von Holst & Mittelstaedt 1950).
- The 2-hop Jacobian from `672` Johnston's Organ mechanosensory/auditory neurons through AMMC to `162` song-command neurons collapses to effective rank **`eRank = 1.63`** (`r99 = 2`) — a **`99.70%` UCM nullspace**!

Real nervous systems do not wire every sensory neuron raw into every motor command. They project high-dimensional local charts through steep nullspace bottlenecks onto compact shared task invariants — the exact structural pattern our multi-spectral `3+1` pointer and knee-stratified operators imitate.
