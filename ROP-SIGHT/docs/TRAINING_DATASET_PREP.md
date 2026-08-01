# Training Dataset Preparation Guide

Step-by-step instructions to transform raw downloads into model-ready training data.

---

## Prerequisites

- RIDIRP downloaded to `Datasets/RIDIRP/`
- FARFUM-RoP downloaded to `Datasets/FARFUM/`
- Python 3.10+ with: `opencv-python`, `pandas`, `numpy`, `Pillow`, `scikit-learn`

```powershell
pip install opencv-python pandas numpy Pillow scikit-learn openpyxl
```

---

## Step 1: Inspect RIDIRP Metadata

Open `Datasets/RIDIRP/database_info.xlsx` (or CSV) and identify label columns:

| Expected columns | Maps to |
|---|---|
| Stage / ROP stage | Task: Stage classification |
| Zone | Task: Zone classification |
| Plus / Plus disease | Task: Plus classification |
| Patient ID | Split grouping key |
| Gestational age, birth weight | Optional v2 fusion features |

Run inspection:

```powershell
python scripts/inspect_ridirp_labels.py
```

---

## Step 2: Preprocessing Pipeline

Apply to every image before training or inference:

```text
Raw image (JPEG/PNG)
    │
    ▼
1. Load RGB (OpenCV / Pillow)
    │
    ▼
2. FOV detection — Hough circle or contour on thresholded grayscale
    │
    ▼
3. Crop to circular FOV bounding box
    │
    ▼
4. Illumination correction — subtract large Gaussian blur background
    │
    ▼
5. CLAHE on LAB L-channel (clipLimit=2.0, tileGridSize=(8,8))
    │
    ▼
6. Resize to 224×224 (aspect-ratio preserving + black padding)
    │
    ▼
7. Normalize — ImageNet mean/std
    │
    ▼
Save to training/processed/
```

**Do not apply heavy color jitter during preprocessing** — only during training augmentation.

---

## Step 3: Patient-Level Split (Critical)

Never split by image. Split by **patient ID** to prevent leakage.

```python
# Pseudocode
patient_ids = df['patient_id'].unique()
train_pts, temp_pts = train_test_split(patient_ids, test_size=0.30, random_state=42)
val_pts, test_pts = train_test_split(temp_pts, test_size=0.50, random_state=42)
# Result: 70% train / 15% val / 15% test patients
```

Save split manifests:

```text
training/splits/
├── train.csv      # image_path, stage, zone, plus, patient_id
├── val.csv
└── test.csv
```

---

## Step 4: Label Encoding

| Task | Encoding |
|---|---|
| Stage | 0–5 (int) — merge 4A/4B → 4, 5A/5B/5C → 5 if needed |
| Zone | 1, 2, 3 (int) |
| Plus | 0=No, 1=Pre-Plus, 2=Plus (int) |

Handle missing labels: exclude from that task's loss (multi-task masking).

---

## Step 5: Class Distribution Analysis

Before training, run:

```powershell
python scripts/analyze_class_distribution.py
```

Expected imbalance (approximate):

| Class | Expected frequency |
|---|---|
| Stage 0 (no ROP) | ~40–50% |
| Stage 1–2 | ~30–35% |
| Stage 3+ | ~5–10% |
| Plus disease | ~3–8% |

**Mitigations:**

- Weighted RandomSampler for training loader
- Focal Loss (γ=2, α=class weights)
- Oversample minority classes (Stage 3+, Plus)

---

## Step 6: Training Augmentation (Train Only)

| Transform | Parameters |
|---|---|
| Random rotation | 0–360° |
| Horizontal flip | p=0.5 |
| Vertical flip | p=0.5 |
| Brightness jitter | ±20% |
| Contrast jitter | ±20% |
| Random erasing | 5–15% area, p=0.3 |

**Avoid:** heavy saturation shifts, aggressive color transforms.

---

## Step 7: IQA Label Generation

For the quality gate model, auto-label RIDIRP images:

| Heuristic result | Label |
|---|---|
| All checks pass | AQ (1) |
| 1–2 minor issues | PQ (2) |
| Any critical fail (blur, no FOV) | NAQ (0) |

Manually review ~200 edge cases and correct labels.

Save: `training/splits/iqa_train.csv`

---

## Step 8: FARFUM-RoP as External Validation

Do **not** include FARFUM images in RIDIRP train/val/test.

Use FARFUM only for:

- Plus disease AUC on unseen demographic (Iranian population)
- Calibration of confidence thresholds
- Inter-expert agreement analysis (5 annotations per image)

---

## Step 9: HVDROPDB for XAI Validation

Use segmentation masks to verify Grad-CAM++ heatmaps overlap with:

- Vessel regions (Plus disease cases)
- Demarcation lines / ridges (Stage 1–2 cases)
- Optic disc (should NOT be primary attention for stage classification)

Metric: intersection-over-union between top-20% saliency pixels and ground-truth mask.

---

## Step 10: Final Directory Layout

```text
training/
├── raw/                    # Symlinks or copies of selected images
├── processed/
│   ├── train/              # 224×224 preprocessed JPEGs
│   ├── val/
│   └── test/
├── splits/
│   ├── train.csv
│   ├── val.csv
│   ├── test.csv
│   ├── iqa_train.csv
│   └── class_weights.json
└── manifests/
    └── preprocessing_log.json
```

---

## Estimated Timeline

| Step | Duration |
|---|---|
| Download datasets | 1–2 hours (depends on bandwidth) |
| Inspect labels + clean | 2–4 hours |
| Preprocess all images | 2–3 hours (CPU batch script) |
| Create splits + analyze distribution | 1 hour |
| IQA auto-labeling + manual review | 3–4 hours |
| **Total prep time** | **~1–2 days** |

Training itself (EfficientNet-B0, ~50 epochs) adds 4–8 hours on GPU, or overnight on CPU.

---

## Next Step After Prep

Only when `training/splits/train.csv` exists and class distribution is reviewed:

→ Begin PyTorch training notebook/script (Phase 5 in project plan)

Do **not** start the desktop app until at least a baseline `.onnx` model exists for integration testing.
