# Project Review — ROP-SIGHT Architectural Review

This document contains a comprehensive architectural audit and review of the ROP-SIGHT project prior to any modification of code or system assets.

---

## 1. Current Completion Status
*   **Documentation (PRD, Research, AI Task Definition, Prep Guides, Wireframes)**: ~95% complete. The planning documents are highly thorough, with predefined thresholds, clear UI requirements, and exact network architectures.
*   **Scripts**: ~50% complete. Baseline python scripts for downloading and inspecting exist, but lack reference downloading capabilities and preprocessing implementations.
*   **Datasets**: ~33% complete. RIDIRP (the primary training dataset) is downloaded but misaligned to the workspace root directory. FARFUM (validation set) and HVDROPDB (test set) are missing.
*   **Medical Literature**: 0% complete. PDF placeholders are empty.

---

## 2. Strengths & Weaknesses

### Strengths
1.  **Clinically Aware Pipeline**: The multi-head model architecture (EfficientNet-B0 backbone with Stage, Zone, and Plus output heads) is highly optimized for offline desktop environments.
2.  **Safety Guardrail (IQA)**: The inclusion of an Image Quality Assessment (IQA) gate model is a major clinical strength, rejecting blurry or poorly exposed images before AI classification occurs.
3.  **Traceability**: Urgency recommendations (Normal, Watch, Urgent, Critical) are mapped using ETROP guidelines in a deterministic rules engine rather than an end-to-end black box, ensuring transparency.

### Weaknesses
1.  **Missing Crucial Datasets**: Complete absence of FARFUM and HVDROPDB, which are necessary for validation of the Plus classifier and XAI heatmaps.
2.  **Duplicate Artifacts**: Identical files (`PRD.md` and `RESEARCH_REPORT.md`) are present both in `ROP-SIGHT/docs/` and the workspace root.
3.  **Severe Label Imbalances**:
    *   No cases of Stage 4A, 4B, or 5 in the dataset.
    *   No cases of Pre-Plus in the dataset.
4.  **Missing Script**: `download_references.py` is referenced in the catalog but not present on disk.

---

## 3. Missing Components
1.  **`scripts/download_references.py`**: Needed to download open-access guidelines and research papers.
2.  **FARFUM-RoP Image Set**: 1,533 validation fundus images.
3.  **HVDROPDB Image Set**: Zero-shot explainability test set.
4.  **Medical Guideline PDFs**: Clinical references (ICROP3, AAP 2018 guidelines).
5.  **Figma reference screenshots**: Commercial screenshots from RetCam and Phoenix ICON (planned in study but not yet captured).

---

## 4. Recommended Build Order

```mermaid
graph TD
    A[Align File Layout] --> B[Download FARFUM & HVDROPDB]
    B --> C[Implement Preprocessing Script]
    C --> D[Create Patient-Level Splits]
    D --> E[Train ML Baseline PyTorch]
    E --> F[Export baseline ONNX model]
    F --> G[Build PySide6 Desktop Interface]
    G --> H[Integrate ONNX Runtime inference]
    H --> I[Verify & package with PyInstaller]
```

1.  **Align File Layout**: Move the misaligned RIDIRP folders (`images`, `images_stack`, `images_stack_without_captions(7)`, and `infant_retinal_database_info.xlsx`) from the workspace root into the correct path: `ROP-SIGHT/Datasets/RIDIRP/`.
2.  **Download FARFUM and HVDROPDB**: Fetch and extract missing datasets to `Datasets/FARFUM/` and `Datasets/HVDROPDB/`.
3.  **Implement Preprocessing Script**: Write the CLAHE, circular cropping, and resized-to-224 pipeline.
4.  **Create Patient-Level Splits**: Implement splitting script based on Patient ID (70/15/15) to prevent leakage.
5.  **Train PyTorch Baseline**: Train Multi-Task EfficientNet-B0 on RIDIRP.
6.  **ONNX Export & Integration**: Export to ONNX and build the PySide6 UI.

---

## 5. Risk Assessment

1.  **Underfitting on Severe Cases**: Due to zero occurrences of severe stages (4A/4B/5) in the training dataset, the model will be blind to total retinal detachments. It must be merged or noted that the classifier is only valid for Stage 0-3 detection.
2.  **Pre-Plus Calibration Failures**: Since Pre-Plus cases are missing in training, the classifier will treat the No-Plus vs Plus boundary as binary. Calibration on FARFUM-RoP (which has expert labels for all three) is critical to prevent high false-negative rates on borderline cases.
3.  **Cross-Device Generalization**: Model performance might degrade when dealing with images from devices other than RetCam 3 and Phoenix ICON. Evaluation on HVDROPDB (which has Forus neo images) is critical.

---

## 6. Technical Debt
*   **Duplicate Root Files**: Root-level copies of the PRD and research report are redundant and should be cleaned up post-Phase 0.
*   **Incomplete requirements**: `requirements.txt` does not include requirements for training (PyTorch, torchvision, etc.) or inference (onnxruntime).
