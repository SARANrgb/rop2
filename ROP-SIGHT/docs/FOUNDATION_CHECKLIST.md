# Foundation Checklist — Days 1–10

Track completion before writing any application code.

**Project:** ROP-SIGHT Professional  
**Start date:** July 31, 2026

---

## Phase 1: Research & Planning

### Datasets

| # | Task | Status | Notes |
|---|---|---|---|
| 1.1 | Create folder structure | ✅ Done | `ROP-SIGHT/Datasets/` |
| 1.2 | Download RIDIRP (~2.4 GB) | ⬜ Pending | Run `scripts/download_datasets.ps1` or Kaggle CLI |
| 1.3 | Download FARFUM-RoP | ⬜ Pending | Figshare collection 6721269 |
| 1.4 | Download HVDROPDB | ⬜ Pending | Mendeley Data DOI 10.17632/xw5xc7xrmp.3 |
| 1.5 | Verify Kaggle ROP mirror | ⬜ Pending | Same as RIDIRP; optional duplicate check |
| 1.6 | Run dataset verification script | ⬜ Pending | `python scripts/verify_datasets.py` |
| 1.7 | Record checksums in manifest | ⬜ Pending | `Datasets/Metadata/download_manifest.json` |

### Medical References

| # | Task | Status | Notes |
|---|---|---|---|
| 2.1 | Download ICROP3 PDF | ⬜ Pending | See `References/REFERENCES_CATALOG.md` |
| 2.2 | Download AAP 2018 Screening Guidelines | ⬜ Pending | |
| 2.3 | Download WHO Preterm Care Guidelines | ⬜ Pending | |
| 2.4 | Download Plus Disease papers (i-ROP DL) | ⬜ Pending | |
| 2.5 | Download ETROP / CRYO-ROP papers | ⬜ Pending | |
| 2.6 | Download Treatment guidelines (BEAT-ROP, RAINBOW) | ⬜ Pending | |
| 2.7 | Read ICROP3 + AAP guidelines (priority) | ⬜ Pending | ~2–3 hours reading |

### Existing Software Study

| # | Task | Status | Notes |
|---|---|---|---|
| 3.1 | Study RetCam workflow | ⬜ Pending | See `Research/SOFTWARE_STUDY.md` |
| 3.2 | Study Phoenix ICON workflow | ⬜ Pending | |
| 3.3 | Study Forus 3nethra neo | ⬜ Pending | |
| 3.4 | Install RadiAnt DICOM Viewer (free trial) | ⬜ Pending | UI reference for Windows |
| 3.5 | Install Weasis (free, open source) | ⬜ Pending | DICOM viewer reference |
| 3.6 | Capture screenshots → `Research/Software-Screenshots/` | ⬜ Pending | Min 5 per tool |
| 3.7 | Document workflow patterns | ⬜ Pending | Patient reg, viewer, report, nav |

---

## Phase 2: Product Definition

| # | Task | Status | Notes |
|---|---|---|---|
| 4.1 | Write PRD | ✅ Done | `docs/PRD.md` |
| 4.2 | Write Research Report | ✅ Done | `docs/RESEARCH_REPORT.md` |
| 4.3 | Define user roles (Technician, Ophthalmologist, Admin) | ✅ Done | In PRD §5.2 |
| 4.4 | Define complete workflow | ✅ Done | In PRD §6 |
| 4.5 | Review PRD with team | ⬜ Pending | Sign-off required |

---

## Phase 3: Technology

| # | Task | Status | Notes |
|---|---|---|---|
| 5.1 | Confirm tech stack | ✅ Done | PySide6, PyTorch, OpenCV, SQLite, ReportLab |
| 5.2 | Decide AI model (EfficientNet-B0) | ✅ Done | See `docs/AI_TASK_DEFINITION.md` |
| 5.3 | Decide inference runtime (ONNX) | ✅ Done | In PRD §18 |
| 5.4 | Set up Python dev environment | ⬜ Pending | After dataset download |

---

## Phase 4: UI Design

| # | Task | Status | Notes |
|---|---|---|---|
| 6.1 | Create wireframe specifications | ✅ Done | `docs/UI_WIREFRAMES.md` |
| 6.2 | Build Figma mockups from wireframes | ⬜ Pending | Import specs into Figma |
| 6.3 | Design Login screen | ⬜ Pending | Figma |
| 6.4 | Design Dashboard | ⬜ Pending | Figma |
| 6.5 | Design Patient List / Registration | ⬜ Pending | Figma |
| 6.6 | Design Image Viewer + AI Results | ⬜ Pending | Figma |
| 6.7 | Design Report preview | ⬜ Pending | Figma |
| 6.8 | Design Settings | ⬜ Pending | Figma |
| 6.9 | Team review of Figma designs | ⬜ Pending | Sign-off before coding |

---

## Phase 5: AI Preparation

| # | Task | Status | Notes |
|---|---|---|---|
| 7.1 | Decide exact AI tasks | ✅ Done | Multi-task: Stage + Zone + Plus + IQA |
| 7.2 | Inspect RIDIRP label columns | ⬜ Pending | After download |
| 7.3 | Create patient-level splits | ⬜ Pending | See `docs/TRAINING_DATASET_PREP.md` |
| 7.4 | Preprocess images (224×224) | ⬜ Pending | |
| 7.5 | Analyze class distribution | ⬜ Pending | |
| 7.6 | Generate IQA labels | ⬜ Pending | |
| 7.7 | Train baseline EfficientNet-B0 | ⬜ Pending | Phase 5 — after prep complete |
| 7.8 | Export ONNX model | ⬜ Pending | |

---

## Gate Criteria — Ready to Code?

All of the following must be ✅ before starting PySide6 application code:

- [ ] RIDIRP downloaded and verified (6,004 images)
- [ ] At least one validation dataset available (FARFUM or HVDROPDB)
- [ ] ICROP3 + AAP guidelines read
- [ ] Software study completed with screenshots
- [ ] Figma designs approved
- [ ] Training splits created (`training/splits/train.csv`)
- [ ] PRD reviewed by team

**Minimum to start AI training (can parallelize with UI design):**

- [ ] RIDIRP downloaded
- [ ] Labels inspected
- [ ] Preprocessing script tested on 10 sample images

---

## Daily Plan Suggestion

| Day | Focus |
|---|---|
| **Day 1** | Download RIDIRP + FARFUM. Read ICROP3. |
| **Day 2** | Download HVDROPDB + medical PDFs. Start software study. |
| **Day 3** | Complete software study. Install RadiAnt + Weasis. |
| **Day 4** | Inspect RIDIRP labels. Create train/val/test splits. |
| **Day 5** | Preprocess images. Analyze class distribution. |
| **Day 6** | Figma: Login, Dashboard, Patient screens. |
| **Day 7** | Figma: Image Viewer, AI Results, Heatmap. |
| **Day 8** | Figma: Report, Settings. Team design review. |
| **Day 9** | Generate IQA labels. Finalize training manifest. |
| **Day 10** | Gate review. Start coding OR start model training. |

---

## Progress Summary

| Category | Done | Total | % |
|---|---|---|---|
| Datasets | 1 | 7 | 14% |
| References | 0 | 7 | 0% |
| Software study | 0 | 7 | 0% |
| Product docs | 4 | 5 | 80% |
| Technology | 3 | 4 | 75% |
| UI design | 1 | 9 | 11% |
| AI prep | 1 | 8 | 13% |

**Overall foundation progress:** ~30% (documentation complete; downloads and hands-on work pending)

Update this file as tasks complete.
