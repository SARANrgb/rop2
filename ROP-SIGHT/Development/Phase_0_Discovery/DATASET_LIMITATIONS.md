# Dataset Limitations — ROP-SIGHT Quality & Scope Audits

This document lists the critical clinical and statistical limitations discovered during the RIDIRP dataset audit, along with their direct engineering impacts and recommended mitigations.

---

## 1. Complete Absence of Severe ROP Stages (Stages 4 & 5)

*   **Evidence**: The `database` sheet contains **0** occurrences of diagnosis codes `5` (Stage 4A), `6` (Stage 4B), and `7` (Stage 5).
*   **Impact**: The multi-class ROP stage classifier cannot learn to identify partial or total retinal detachments. If presented with a severe Stage 4 or 5 image, the model will output a false classification (most likely Stage 3 or Stage 0), presenting a severe diagnostic hazard.
*   **Mitigations**:
    *   **Scope Restriction**: Limit the MVP staging classifier's output classes to Stage 0, Stage 1, Stage 2, and Stage 3. Explicitly document in the application that the tool does not detect Stage 4/5 detachments.
    *   **Clinical Disclaimer**: Add a prominent UI banner explaining that any suspected detachment must bypass AI screening and go directly to emergency surgical consultation.
    *   **Future Phase**: Source external public or private clinical datasets containing Stage 4/5 fundus images for version 2.0.

---

## 2. Complete Absence of Pre-Plus Disease

*   **Evidence**: The `database` sheet contains **0** occurrences of `PLUS FORM (PF)` code `1` (Pre-Plus). It only contains normal (`0`) and plus (`2`).
*   **Impact**: It is impossible to train a 3-class plus classifier (Normal vs. Pre-Plus vs. Plus) using RIDIRP alone. Under binary classification, borderline "pre-plus" cases (which require close monitoring) might be classified as Normal, increasing false negative rates.
*   **Mitigations**:
    *   **External Calibration**: Program the training validation step to run on the `FARFUM-RoP` dataset, which contains expert annotations for all three classes (Normal, Pre-Plus, Plus), to evaluate the binary model's behavior on borderline images.
    *   **Heuristic Warning Zone**: Implement a probability threshold warning in the application rules engine. If the model outputs a Plus probability between `0.35` and `0.70`, the system will flag the image as "Potential Pre-Plus / Watch" to the clinician.

---

## 3. Presence of Non-ROP Pathologies

*   **Evidence**: Diagnosis codes `10` (hamartoms), `11` (hemorrhage), `12` (hypoplasia n.II), and `13` (toxoplasma) account for **110** exam series records (~22.7% of the dataset).
*   **Impact**: These conditions are not ROP stages. If mixed into the training pipeline as ROP cases, the model will associate unrelated clinical features (such as hemorrhages or structural nerve hypoplasia) with standard ROP stages, causing high false-alarm rates during screening.
*   **Mitigations**:
    *   **Quarantine Strategy**: Quarantine these records rather than permanently excluding or deleting them from the pipeline. Move records with codes `DG10` (hamartoms), `DG11` (hemorrhage), `DG12` (hypoplasia n.II), and `DG13` (toxoplasma) into a dedicated `training/abnormal_cases/` directory and split manifest to isolate them from standard ROP Staging while preserving their value for future Abnormality Detection, Out-of-Distribution (OOD) Detection, Open-set Recognition, and Clinical Warning Systems.
    *   **Abnormality Training**: Utilize the hemorrhage (`DG11`) and other abnormal images to train the Image Quality Assessment (IQA) gate model or validate open-set clinical warnings rather than standard ROP staging.

---

## 4. Extreme Class Imbalance

*   **Evidence**: Staging labels are highly skewed toward physiological/healthy states. Stage 0 (physiological) has **278** entries (~57.4%), whereas Stage 3 has only **4** entries (~0.8%). Plus disease accounts for only **21** entries (~4.3%).
*   **Impact**: Standard cross-entropy loss will bias the model toward predicting Stage 0 and Normal (No Plus), completely failing to detect the rare, high-severity treatment-requiring cases (Stage 3 and Plus).
*   **Mitigations**:
    *   **Loss Function**: Train using Focal Loss (with $\gamma=2$ and class weights) to penalize incorrect predictions on rare classes.
    *   **Weighted Sampling**: Implement a `WeightedRandomSampler` in the PyTorch training dataloader to ensure minority classes are oversampled during batch generation.
    *   **Augmentation**: Apply focused augmentation (random crops, rotation, lighting adjustments) exclusively to Stage 3 and Plus images.

---

## 5. Lack of Left vs. Right Eye Metadata

*   **Evidence**: There are no columns indicating Left/Right eye in the database metadata, and there are no `OD` (Oculus Dexter) or `OS` (Oculus Sinister) tags in the image filenames.
*   **Impact**: Automating progression tracking per eye (which is standard for clinical ROP screening) is impossible using filename parsing alone.
*   **Mitigations**:
    *   **Manual GUI Separation**: Design the desktop application interface to force the technician to drag-and-drop images explicitly into separate "Left Eye (OS)" and "Right Eye (OD)" tabs, recording this relationship in the local SQLite database.
