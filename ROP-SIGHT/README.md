# ROP-SIGHT Professional

AI-assisted, offline desktop tool for Retinopathy of Prematurity (ROP) screening and reporting.

**Status:** Phase 1 — Research & Planning (Foundation)  
**Last updated:** July 31, 2026

---

## Project Structure

```text
ROP-SIGHT/
├── Datasets/              # Raw public datasets (download here)
│   ├── RIDIRP/            # Primary training set (6,004 images)
│   ├── FARFUM/            # Plus disease validation (1,533 images)
│   ├── HVDROPDB/          # Segmentation / cross-camera test
│   ├── Kaggle/            # Additional public ROP collections
│   └── Metadata/          # Dataset catalogs, licenses, checksums
├── References/            # Medical PDFs and clinical guidelines
│   ├── Clinical-Guidelines/
│   ├── Classification-Papers/
│   ├── Plus-Disease-Papers/
│   └── Treatment-Guidelines/
├── Research/              # Competitive analysis and software study
│   ├── Software-Screenshots/
│   └── Competitive-Analysis/
├── docs/                  # PRD, research report, wireframes, checklists
├── design/wireframes/     # Figma-ready UI specifications
├── scripts/               # Dataset download and preprocessing scripts
└── training/              # Prepared ML splits (created after download)
    ├── raw/
    ├── processed/
    └── splits/
```

---

## Quick Start (Foundation Phase)

### 1. Download datasets

```powershell
cd "D:\New Folder(1)\rop\ROP-SIGHT\scripts"
.\download_datasets.ps1
```

Or run individual Python helpers after installing dependencies:

```powershell
pip install kaggle figshare requests
python download_datasets.py --dataset ridirp
```

### 2. Download medical references

See [References/REFERENCES_CATALOG.md](References/REFERENCES_CATALOG.md) for PDF links and download instructions.

### 3. Review planning documents

| Document | Purpose |
|---|---|
| [docs/PRD.md](docs/PRD.md) | Product requirements (complete) |
| [docs/RESEARCH_REPORT.md](docs/RESEARCH_REPORT.md) | Evidence-based research foundation |
| [docs/AI_TASK_DEFINITION.md](docs/AI_TASK_DEFINITION.md) | Exact AI tasks and model scope |
| [docs/TRAINING_DATASET_PREP.md](docs/TRAINING_DATASET_PREP.md) | How to prepare training data |
| [docs/UI_WIREFRAMES.md](docs/UI_WIREFRAMES.md) | Figma-ready screen specifications |
| [docs/FOUNDATION_CHECKLIST.md](docs/FOUNDATION_CHECKLIST.md) | 7–10 day checklist tracker |

---

## Technology Stack (Decided)

| Component | Technology |
|---|---|
| Desktop UI | PySide6 (Qt 6) |
| AI Training | PyTorch |
| AI Inference | ONNX Runtime |
| Image Processing | OpenCV |
| Database | SQLite + SQLCipher |
| Reports | ReportLab |
| Charts | Matplotlib |
| Packaging | PyInstaller |

---

## AI Task Summary (v1.0)

**Primary:** Multi-task classification — ROP Stage (0–5), Zone (I/II/III), Plus Disease (No/Pre-Plus/Plus)  
**Secondary:** Image quality assessment (Acceptable / Possibly Acceptable / Not Acceptable)  
**Explainability:** Grad-CAM++ heatmaps  
**Training data:** RIDIRP (train) → FARFUM-RoP (validation) → HVDROPDB (XAI test)

Full rationale: [docs/AI_TASK_DEFINITION.md](docs/AI_TASK_DEFINITION.md)

---

## Do NOT Start Coding Until

- [ ] All datasets downloaded and verified
- [ ] Medical references collected
- [ ] Software study completed (RetCam, Phoenix ICON, etc.)
- [ ] PRD reviewed and signed off
- [ ] UI wireframes approved in Figma
- [ ] Training dataset prepared with train/val/test splits

Track progress: [docs/FOUNDATION_CHECKLIST.md](docs/FOUNDATION_CHECKLIST.md)

---

## License & Disclaimer

This project is for **research and hackathon demonstration**. ROP-Sight is an **assistive tool**, not an autonomous diagnostic device. All AI outputs require clinician review.

Dataset licenses vary (mostly CC BY 4.0). See `Datasets/Metadata/DATASET_CATALOG.md` for per-dataset terms.
