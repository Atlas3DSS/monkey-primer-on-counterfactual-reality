# 02. TLPQ & The Small-Integer Ladder (`1 -> 2 -> 3 -> 4 -> 5`)

## What `TLPQ` Means

**`TLPQ`** is the shorthand coordinate frame behind everything in this repository:

> **At any given `T`ime, at any given `L`ayer, from any given `P`erspective, with any given `Q`uotient** — bounded by Sutton's Bitter Lesson and falsified empirically on hardware.

| Axis | Plain-English Question | Concrete Example in an AI System |
|---|---|---|
| **`T` — Time** | *When in the sequence or lifecycle is this state observed?* | Token step `t`, before vs. after a tool call, pre-retry vs. post-retry |
| **`L` — Layer** | *At what depth of processing does this representation sit?* | Raw byte/audio input, early encoder layer, mid residual stream, output logit |
| **`P` — Perspective** | *Which sensor, modality, speaker, or hypothesis frame is looking?* | Eyes (text/vision) vs. Ears (speech) vs. Hands/Mouth (motor/sign); `W+` believer vs. `W-` skeptic |
| **`Q` — Quotient** | *Which details were folded together as "equivalent" — and what residual was dropped?* | 4-bit quantization bucket, exact canonical hash, orthographic collapse of two homophones |

Three structural rules govern `TLPQ`:

1. **`T` and `L` are interchangeable-ish.** Depth in a neural network (`L`) and steps unrolled across time (`T`) trade off against each other (a deeper feedforward step vs. a recurrent or iterative pass).
2. **Any slot can expand into a dyad, tuple, or quaternion.** None of the four coordinates is forced to be a single scalar number. If a perspective needs two opposing views (dyad) or four coupled components (quaternion), that slot expands locally without redesigning the whole frame.
3. **Never flatten prematurely ("monkey flatten wrong").** When you crush `(T, L, P, Q)` down into one flat average vector, you destroy the very contrasts that let you inspect, edit, or swap concepts cleanly later.

---

## Reversibility About `=` (Log the Residual)

Whenever a system maps input `X` to a compressed or simplified form `Z`:

```text
X  =  Z  +  R
      │     └── exact residual (what the quotient Q threw away)
      └──────── compact structured view
```

In physics and computer science (Landauer 1961; Bennett 1973), erasing bits without keeping the residual is irreversible — once you discard the difference, you can never walk backward across `=` to recover the original state.

When you **log the residual `R`** explicitly (even as a tiny sidecar or exact byte stream), every step stays reversible about `=`:

- **Zero hidden loss:** In lossless tokenization (`H(Z|X) = 0`), peeling out case, formatting, or XML markup into an exact bijection shrinks the main stream while preserving exact SHA-256 round-trip identity.
- **Inspectable distortion:** In lossy neural compression (3-bit or 4-bit weights), tracking the exact layer-by-layer residual shows precisely *which* layers tolerate heavy compression and *which* cliff immediately.

---

## The Small-Integer Ladder (`1 -> 2 -> 3 -> 4 -> 5`)

Small integers show up repeatedly across our architectures — not as numerology, and never as mystical claims, but as concrete **minimum structural thresholds** for what an operator can do:

| Count | Structural Role | Plain-English Intuition | Concrete Engineering Example |
|---|---|---|---|
| **`1`** | **Unity (real, zero contrast)** | A single point with nothing to compare against. True on its own, unable to detect error or direction. | One unverified model output; one modality alone. |
| **`2`** (`1 + 1`) | **The First Cut (refutation / polarity)** | Two ones side by side create the first real contrast: `same` vs. `different`, `proposal` vs. `counterexample`. Because it splits unity, `2` is what breaks false certainty. | Exact pair comparison; Belnap 2-bit channels; `W+` vs. `W-` twin worlds. |
| **`3`** (`2 + 1`) | **Minimal Frame (unpinned triad)** | Three points span a plane or hold three distinct sensory channels, yet a 3-point frame still floats or flips freely until anchored from outside. | Three local modalities (**Eyes**, **Ears**, **Mouth/Hands**); 2D local chart coordinates. |
| **`4`** (`3 + 1`) | **Rigid Closure (stops the shape from drifting)** | Adding a 4th anchor point pins a floating 3-tuple into a rigid frame (like a tetrahedron, a 4-component unit quaternion, or 3 sensory bands + 1 shared pointer) — provided the residual stays bounded. | **3+1** architecture (Eyes + Ears + Mouth/Hands + **Global Utterance Pointer**); 4-valued Belnap logic (`00/10/01/11`); 4-lane causal delay buffer. |
| **`5`** (`3 + 2`) | **Rotation + Translation Without Flat Grid Lock** | Flat periodic 2D crystals allow 2-, 3-, 4-, and 6-fold rotational tiling, never 5-fold (Crystallographic Restriction: Barlow 1894 / Bieberbach 1911). Combining `3` and `2` breaks periodic grid aliasing, allowing precession/rotation and translation across rounds without locking into a static blind spot. | Phase-precessing rolling windows (anti-aliasing across audit rounds); non-periodic pentagonal/hyperbolic radial codebooks. |

### Anti-Math-Washing Guard

This ladder is a **design checklist for minimum degrees of freedom**, not a claim that integers possess magic properties. Whenever a `4`-component or `5`-fold design is built, it still starts at `S = 0` and must beat simpler `1`- or `2`-component classical baselines on real data before it survives.
