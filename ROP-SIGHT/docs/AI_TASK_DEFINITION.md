# AI Task Definition — ROP-SIGHT v1.0

**Decision date:** July 31, 2026  
**Status:** Approved for hackathon MVP

---

## Executive Decision

For the hackathon MVP, ROP-SIGHT will implement a **multi-task classification pipeline** on single retinal fundus images, with a separate lightweight **image quality gate** running first.

This is the highest-impact scope that fits available public data, offline CPU inference, and the clinical workflow defined in the PRD.

---

## Task 1: Image Quality Assessment (IQA) — Gate Model

**Purpose:** Reject or warn on ungradable images before AI diagnosis runs.

| Class | Label | Action |
|---|---|---|
| AQ | Acceptable Quality | Proceed to ROP classifier |
| PQ | Possibly Acceptable | Proceed with warning banner |
| NAQ | Not Acceptable | Block AI analysis; prompt re-capture |

**Architecture:** MobileNet-V3-Small (~5 MB ONNX)  
**Training data:** RIDIRP images labeled by heuristic rules + manual review of edge cases  
**Reference:** Coyner et al., *Ophthalmology Retina*, 2019

**Heuristic pre-checks (before CNN):**

- Blur: Variance of Laplacian < 100 → fail
- Exposure: mean ROI intensity < 30 or > 230 → fail
- FOV: detected retinal circle < 60% expected area → fail

---

## Task 2: ROP Stage Classification

**Purpose:** Classify disease severity per ICROP3.

| Output | Classes | Notes |
|---|---|---|
| ROP Stage | 0, 1, 2, 3, 4, 5 | Stage 4/5 merged for v1 if class counts too low |
| Confidence | 0.0–1.0 | Softmax probability of predicted class |

**Clinical mapping:**

| Stage | Meaning |
|---|---|
| 0 | Immature vasculature, no ROP |
| 1 | Demarcation line |
| 2 | Ridge |
| 3 | Extraretinal fibrovascular proliferation |
| 4 | Partial retinal detachment |
| 5 | Total retinal detachment |

**Class imbalance strategy:** Focal Loss (γ=2), oversampling Stage 3+, weighted sampling

---

## Task 3: Zone Classification

**Purpose:** Identify anatomical location of disease.

| Output | Classes |
|---|---|
| Zone | I, II, III |

Zone I disease carries highest treatment urgency. Posterior Zone II (ICROP3) can be added in v2.

---

## Task 4: Plus Disease Classification

**Purpose:** Detect the primary treatment indicator.

| Output | Classes |
|---|---|
| Plus status | No (0), Pre-Plus (1), Plus (2) |

**Validation:** FARFUM-RoP with 5-expert annotations — use for calibration and uncertainty estimation.

**Clinical significance:** Plus disease → Type 1 ROP → immediate treatment per ETROP.

---

## Task 5: Priority / Referral Classification (Rule-Based, Not ML)

**Purpose:** Convert ML outputs into actionable urgency levels.

Derived from Stage + Zone + Plus using ETROP Type 1/Type 2 rules:

| Priority | Criteria | Color |
|---|---|---|
| Normal | Stage 0–1, no Plus, Zone II/III | Green |
| Watch | Stage 1–2, Pre-Plus, Zone II | Yellow |
| Urgent | Stage 3 Zone II, or Zone I without Plus | Orange |
| Critical | Any Plus, Stage 4–5, A-ROP pattern | Red |

This is a **deterministic rules engine**, not a learned model — ensures clinical traceability.

---

## Task 6: Explainability — Grad-CAM++ Heatmaps

**Purpose:** Show clinicians which retinal regions drove the AI decision.

| Method | Use case | Latency (CPU) |
|---|---|---|
| Grad-CAM++ | Real-time screening overlay | ~500 ms |
| Score-CAM | Detailed analysis mode (v2) | ~2–5 s |

**Validation:** Compare heatmap attention against HVDROPDB vessel/ridge segmentation masks.

---

## Model Architecture (v1.0)

```
Input Image (224×224, preprocessed)
        │
        ▼
┌───────────────────┐
│  EfficientNet-B0  │  ← ImageNet pretrained, fine-tuned on RIDIRP
│  (shared backbone)│
└─────────┬─────────┘
          │ Global Average Pooling
    ┌─────┼─────┐
    ▼     ▼     ▼
 Stage  Zone  Plus
 head   head  head
 (6)    (3)   (3)
```

**Export format:** ONNX (~20 MB)  
**Inference runtime:** ONNX Runtime (CPU, AVX2)  
**Target latency:** < 800 ms per image on Intel i5

---

## What We Are NOT Building in v1

| Excluded | Reason | Planned for |
|---|---|---|
| Autonomous diagnosis | Regulatory; requires FDA clearance | Never (assistive only) |
| Vessel segmentation | Needs HVDROPDB training pipeline | v2 |
| Demographics fusion (GA, BW) | Adds complexity; MS-ROPNet-style | v2 |
| DICOM import | Scope creep for hackathon | v2 |
| Multi-image temporal analysis | Needs session pairing logic | v2 |
| A-ROP dedicated detector | Rare class; insufficient public labels | v2+ |

---

## Success Metrics (Hackathon MVP)

| Metric | Target | Evaluation |
|---|---|---|
| Stage classification AUC | ≥ 0.85 | RIDIRP test split |
| Plus disease AUC | ≥ 0.90 | FARFUM-RoP external validation |
| Zone classification accuracy | ≥ 80% | RIDIRP test split |
| IQA rejection rate on good images | < 5% false reject | Manual review of 100 images |
| Inference time (CPU) | < 1 s per image | Benchmark on target hardware |
| Heatmap clinical plausibility | Qualitative review | 20 images reviewed by team |

---

## Training Pipeline Overview

```
RIDIRP download
      │
      ▼
Preprocessing (FOV crop, CLAHE, normalize)
      │
      ▼
Patient-level train/val/test split (70/15/15)
      │
      ▼
Train EfficientNet-B0 multi-head (PyTorch)
      │
      ▼
Validate on FARFUM-RoP (Plus disease focus)
      │
      ▼
Test XAI on HVDROPDB segmentation masks
      │
      ▼
Export to ONNX → integrate in desktop app
```

Full preprocessing and split details: [TRAINING_DATASET_PREP.md](TRAINING_DATASET_PREP.md)

---

## Decision Rationale

| Alternative considered | Why rejected for v1 |
|---|---|
| Binary Normal vs ROP only | Too simple; doesn't match clinical workflow (stage/zone/plus needed for follow-up) |
| Plus disease only | Ignores staging; can't generate ETROP-based follow-up recommendations |
| ViT / Swin Transformer | Overfits on ~6K images; too slow on CPU |
| Cloud inference | Violates offline-first requirement |
| Single-task models | 3× inference cost; shared backbone is more efficient |

---

**Approved scope:** IQA gate + Multi-task EfficientNet-B0 (Stage + Zone + Plus) + Grad-CAM++ + Rule-based priority engine.
