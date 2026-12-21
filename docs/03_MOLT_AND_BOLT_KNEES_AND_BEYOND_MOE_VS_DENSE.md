# 03. Molt & Bolt, Finding Knees, and Why "MoE vs. Dense" Is the Wrong Question

Three practical engineering ideas explain how this framework turns into working software and hardware efficiency.

---

## 1. Molt & Bolt (Shed the Base Model, Keep Your Brain)

In standard AI workflows, every fine-tune, custom LoRA adapter, and personalized memory is welded permanently to **one specific base model**. Six months later, when a faster, cleaner, or cheaper backbone releases, everything welded to the old model goes in the trash and gets retrained from scratch.

We split ownership cleanly into three pieces:

- **Bullion:** Compact, inspectable personal or domain flat maps (structured knowledge, local charts, verified rules) stored outside the base model's weights.
- **Molt:** Shed the old base model chassis cleanly without losing your Bullion, tools, or small specialized adapters.
- **Bolt (via a Collar):** Fit a thin, low-rank **Collar** — aligned once on plain open text (such as Wikipedia) — onto a completely different model family (for example, moving from Qwen to Llama). Your flat maps and KB-scale adapters snap onto the new backbone zero-shot without retraining your personal data.

The base LLM becomes a replaceable commodity engine block rather than a lock-in vault holding your work hostage.

---

## 2. Finding Knees (Stop Guessing Sizes, Map the Cliffs)

Performance versus size, rank, or bit-width is almost never a smooth straight line. Real neural networks have sharp **knees**: one notch smaller falls off a cliff, while ten times larger barely moves the needle.

Instead of throwing one massive model or one blanket quantization setting at every problem, we measure the exact empirical knees on real hardware and expose them as discrete presets and dials.

### A. Operator-Size Knees (Bytes to Kilobytes)

| Tier | Typical Size | What It Can Do Reliably | Where It Plateaus / Stops Working |
|---|---|---|---|
| **Planck** | `~128 B` | Pure switch or polarity steering (flip a single mode or gate) | Cannot store complex mappings or multi-step rules |
| **Flea** | `~1–10 KB` (rank `4–8`) | Dynamic weight-space gating; injecting learned **nogoods** to prune dead branches cleanly | Plateaus when a task requires brand-new internal routing that the base model lacks |
| **Ant** | `~10–200 KB` (CPU-capable) | Dedicated zero-pickle micro-specialists (op-code routing, multimodal texture/lesion gating) sitting right above the Flea plateau | Narrow scope by design; cannot substitute for broad open-world reasoning |

### B. Architecture-Specific Precision Knees (Verified on Glass)

One-size-fits-all quantization breaks models because different layer math has completely different bit-width cliffs:

| Model / Layer Family | Verified Safe Knee | Measured Behavior |
|---|---|---|
| **Pure Transformers, Vision Encoders, Image/Video VAEs, DiTs** (`Whisper-small.en`, `Flux2-VAE`, `Wan v2`, `LTX-2.5`, `7.1B Qwen-Image DiT`) | **4-bit Balanced AWQ** or **3.000 bpw Hexagonal Weyl-$A_2$** | Holds `0.988–0.999` cosine similarity at `5–12×` smaller disk footprint with `0.0` IEEE-754 disk-reload mismatch (`Whisper-small.en` holds `0.00000` WER vs. FP32 at `3.000 bpw` / `75.09 MB`) |
| **Hybrid Linear-RNN / Gated DeltaNet (`GDN`) Layers** (e.g., `Qwen3.5` recurrent mixers) | **`FP8-E4M3` knee** (not INT4) | Recurrent state layers cliff sharply at INT4 (`0.87–0.89` cosine) and sit cleanly on `FP8-E4M3` (`0.983–0.993` cosine) |
| **2D Radial vs. Flat Codebooks** (open falsification front) | **Uniform 2D disk:** flat `6-gon` Weyl-$A_2$ (`0.00905` MSE). **Real `Whisper` 2D activations:** `7-gon` hyperbolic radial shells (`0.00764` MSE, `-29.0%` vs. flat `6-gon`) | Real neural activations cluster near the origin with rare outliers near the rim; flat lattices waste ~40% of codepoints on the empty rim. **Open check:** angular symmetry (`4/5/6/7/8-gon`) vs. radial shell placement must still be decoupled cleanly on full model weights. |

---

## 3. Why "MoE vs. Dense" Is the Wrong Framing

Much of the AI industry frames architecture as a binary fight between **Dense** models and **Mixture-of-Experts (`MoE`)** models. Both camps share the exact same hidden assumption:

> **That all routing, exact memory, state tracking, and deterministic computation must be baked permanently into one static weight file.**

Look at the failure shape of each monolith:

- **A Dense monolith** fires `100%` of its parameters on every trivial word, punctuation mark, and lookup.
- **A standard MoE monolith** slices that same static giant into pre-frozen expert buckets. You still park massive inactive experts in GPU VRAM, still cannot swap personal or domain knowledge without retraining, and still ask floating-point neural weights to guess exact arithmetic and structured state.

### The Better Framing: Operator-at-the-Right-Knee

Rather than asking *"Dense or MoE?"*, ask **which exact operator sits at the right knee for this slice of the problem**:

1. **Replaceable Base Chassis:** Dense *or* MoE — swappable later via **Molt & Bolt** without throwing away your work.
2. **Ephemeral KB-Scale Fleas & Ants:** Snapped on and off per task in kilobytes — dynamic sparsity without parking 64 giant static experts permanently in VRAM.
3. **Exact External Offload (`Verified Ledger` / `VL Op-Codes`):** Arithmetic, exact-rational state, exact n-gram lookup, and structured constraints execute deterministically on CPU/GPU lanes on demand — waking heavy neural weights only when the task genuinely crosses into open-ended synthesis.
