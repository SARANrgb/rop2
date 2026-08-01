# ROP-SIGHT PROFESSIONAL

## AI-Assisted Retinopathy of Prematurity Screening & Reporting Tool

### Product Requirements Document (PRD) · Software Requirements Specification (SRS) · Technical Design Document (TDD)

---

**Document Version:** 1.0  
**Date:** July 31, 2026  
**Classification:** Confidential — Internal Engineering Document  
**Prepared by:** ROP-Sight Professional Engineering & Research Team

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Literature Review — Understanding ROP](#3-literature-review--understanding-rop)
4. [Market Research & Competitive Analysis](#4-market-research--competitive-analysis)
5. [Product Vision & Scope](#5-product-vision--scope)
6. [Complete User Workflow](#6-complete-user-workflow)
7. [Functional Requirements](#7-functional-requirements)
8. [Non-Functional Requirements](#8-non-functional-requirements)
9. [Image Processing Pipeline](#9-image-processing-pipeline)
10. [AI Research & Model Selection](#10-ai-research--model-selection)
11. [Explainable AI (XAI)](#11-explainable-ai-xai)
12. [Dataset Research](#12-dataset-research)
13. [Desktop Software Architecture](#13-desktop-software-architecture)
14. [UI/UX Design — Screen Specifications](#14-uiux-design--screen-specifications)
15. [Image Viewer — Professional Specification](#15-image-viewer--professional-specification)
16. [Database Design](#16-database-design)
17. [Reporting System Design](#17-reporting-system-design)
18. [Technology Stack Selection](#18-technology-stack-selection)
19. [Security & Compliance](#19-security--compliance)
20. [Performance Requirements & Estimates](#20-performance-requirements--estimates)
21. [Risk Analysis](#21-risk-analysis)
22. [Implementation Roadmap](#22-implementation-roadmap)
23. [Future Scope](#23-future-scope)
24. [References](#24-references)

---

## 1. Executive Summary

**ROP-Sight Professional** is an offline, desktop-based, AI-assisted screening and reporting tool designed for Retinopathy of Prematurity (ROP) — a vasoproliferative retinal disease that is a leading cause of preventable childhood blindness worldwide.

### The Problem

Approximately **50,000 children** are blind or severely visually impaired globally due to ROP (Blencowe et al., 2013, *Pediatric Research*). An estimated **20,000 infants become blind annually**, with 12,300 suffering moderate-to-severe visual impairment (International Eye Foundation, 2023). Middle-income countries — India, China, Latin America, Eastern Europe — are experiencing a "third epidemic" of ROP where improved NICU survival rates have outpaced the implementation of standardized oxygen monitoring and screening programs (Gilbert et al., 1997, *WHO*; IAPB, 2023).

Despite this crisis, there exists **no FDA-cleared or CE-marked autonomous AI software for ROP screening** (as of mid-2026). Existing solutions are either prohibitively expensive hardware systems (RetCam at ~$100,000+), cloud-dependent AI research tools, or specialist-bottlenecked telemedicine pipelines.

### The Solution

ROP-Sight Professional fills this critical gap as:

- An **offline-first** Windows desktop application requiring **no internet** for core functionality
- An **AI-assisted** (not autonomous) screening tool that provides decision support to clinicians
- A **complete clinical workflow** tool: image loading → quality assessment → AI analysis → explainable results → professional PDF reports → local patient history
- A **cost-accessible** software-only solution deployable on standard hospital desktops/laptops
- A tool designed for **NICU doctors, ophthalmologists, neonatologists, and trained healthcare workers**

### Key Differentiators

| Capability | RetCam | 3nethra neo | i-ROP DL | KIDROP | **ROP-Sight Pro** |
|---|---|---|---|---|---|
| Offline Operation | Partial | Partial | ❌ | ❌ | ✅ **Full** |
| AI Screening | ❌ | ❌ | ✅ (Cloud) | ❌ (Human) | ✅ **Local** |
| Explainable AI | ❌ | ❌ | ❌ | ❌ | ✅ **Heatmaps** |
| PDF Reports | Basic | Basic | ❌ | ❌ | ✅ **Professional** |
| Cost | ~$100K+ | Lower | Research | Free | ✅ **Software-only** |
| Local Patient DB | ❌ | ❌ | ❌ | ❌ | ✅ **Encrypted** |

> [!IMPORTANT]
> ROP-Sight Professional is an **assistive tool**, not an autonomous diagnostic device. All AI outputs require clinician review and confirmation. The software does **not** replace professional medical judgment.

---

## 2. Problem Statement

### 2.1 Global Burden of ROP

Retinopathy of Prematurity (ROP) is a **leading cause of preventable childhood blindness** worldwide. The disease disproportionately affects:

- **Premature infants** born at ≤30 weeks gestational age
- **Very low birth weight infants** (≤1,500 grams)
- **Infants in developing countries** where NICU survival is improving but screening infrastructure lags

| Metric | Value | Source |
|---|---|---|
| Children blind/impaired from ROP globally | ~50,000 | Blencowe et al., 2013 |
| Annual new cases of ROP blindness | ~20,000 | IEF, 2023 |
| Moderate-severe impairment annually | ~12,300 | IEF, 2023 |
| ROP incidence in infants <1500g | 40–60% | AAO, 2023 |
| Treatment-requiring ROP in infants <1250g | ~6–8% | ETROP, 2003 |

### 2.2 Specific Problems Addressed

#### 2.2.1 Shortage of Trained ROP Specialists
There is a **critical, worsening shortage** of pediatric ophthalmologists qualified in ROP screening. A recent study found that **32% of active ROP screeners plan to stop screening within 5 years**, with **77% citing retirement** as the primary reason (ARVO Journals, 2023). The supply of new specialists is not keeping pace with demand.

#### 2.2.2 Delayed Diagnosis
Manual scheduling, hospital transfers, and absence of on-site screeners mean infants frequently miss their **narrow 4-week screening window**. Late diagnosis significantly worsens prognosis — the disease can progress from Stage 1 to Stage 4 (partial retinal detachment) within weeks.

#### 2.2.3 High Inter-Observer Variability
Traditional binocular indirect ophthalmoscopy (BIO) leaves **no objective photographic record**. Interpretation of "Plus disease" — the key indicator for treatment — is notoriously subjective. Studies show **significant disagreement even among experts** (NIH, 2023), leading to inconsistent treatment decisions.

#### 2.2.4 Equipment Cost Barriers
RetCam systems cost **>$100,000**, putting them out of reach for most rural hospitals and developing-country NICUs. Even lower-cost alternatives like 3nethra neo (~$15,000–30,000) represent significant capital expenditure.

#### 2.2.5 Rural & Remote Hospital Challenges
Rural NICUs lack specialized ophthalmologists. Infants must be **transferred >60 miles** for eye exams, incurring significant medical risk and transport costs (ARVO, 2023). Telemedicine solutions require reliable internet, which is often unavailable.

#### 2.2.6 No Offline AI Tools Exist
As of 2026, **all AI-based ROP screening tools** (i-ROP, DeepROP) operate as cloud-dependent research systems. There is no commercially available offline AI tool for ROP screening that can run on a standard desktop computer without internet connectivity.

#### 2.2.7 Manual Reporting Burden
Clinicians spend significant time writing screening reports manually. There is no standardized, automated reporting system that integrates AI findings with clinical notes into professional PDF reports.

### 2.3 Where Software Can Help

```
┌─────────────────────────────────────────────────────────────────┐
│                    CURRENT ROP WORKFLOW                         │
│                                                                 │
│  Image Capture → Manual Exam → Subjective Grading → Paper Report│
│       ↑              ↑              ↑                ↑          │
│   Expensive       Specialist     Variable         Time-          │
│   Hardware        Required       Results         Consuming       │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│                ROP-SIGHT PROFESSIONAL FILLS                      │
│                                                                 │
│  Any Camera → Auto Quality → AI-Assisted → Professional PDF     │
│  Input          Check         Screening      Report             │
│       ↑              ↑              ↑                ↑          │
│   Software       Automated     Consistent      Instant          │
│   Only           Validation    + Explainable   Generation       │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Literature Review — Understanding ROP

### 3.1 Disease Overview

**Retinopathy of Prematurity (ROP)** is a developmental vasoproliferative disorder that affects the incompletely vascularized retina of premature infants (National Eye Institute [NEI] / NIH, 2023).

#### 3.1.1 Pathophysiology

ROP develops in a **biphasic manner**:

**Phase 1 — Hyperoxic / Vaso-obliterative:**
In utero, the retina develops under a relatively hypoxic environment, which drives normal vascularization mediated by Vascular Endothelial Growth Factor (VEGF). Premature birth abruptly shifts the infant to a hyperoxic extrauterine environment — often exacerbated by supplemental oxygen therapy. This hyperoxia **downregulates VEGF**, halting normal retinal vessel growth and causing regression of existing immature vessels (AAO, 2023; Chen et al., 2021, *StatPearls*).

**Phase 2 — Vasoproliferative:**
As the infant matures and metabolic oxygen demand increases, the large avascular peripheral retina becomes severely ischemic. This hypoxia triggers a **massive, pathological release of VEGF**, resulting in disorganized extraretinal fibrovascular proliferation (neovascularization) (Smith, 2004, *Ment Retard Dev Disabil Res Rev*). If untreated, these abnormal vessels form **fibrous scar tissue that contracts**, potentially causing tractional retinal detachment and **permanent blindness**.

#### 3.1.2 Risk Factors

| Risk Factor | Details | Source |
|---|---|---|
| Low Gestational Age | ≤30 weeks — most significant risk factor | Cleveland Clinic, 2023 |
| Low Birth Weight | ≤1,500 grams | MDPI, 2023 |
| Oxygen Supplementation | Unregulated or fluctuating O₂ therapy | AAO, 2023 |
| Systemic Instability | RDS, hypotension, sepsis, IVH | Ovid, 2023 |
| Multiple Gestation | Twins/triplets at higher risk | AAP, 2018 |

### 3.2 ICROP3 Classification

The **International Classification of Retinopathy of Prematurity, Third Edition (ICROP3)** is the global standard for diagnosing and communicating ROP severity.

> **Citation:** Chiang MF, Quinn GE, Fielder AR, et al. International Classification of Retinopathy of Prematurity, Third Edition. *Ophthalmology*. 2021;128(10):e51-e68.

#### 3.2.1 Zones (Location of Disease)

```
         ┌───────────────────────────────┐
         │          ZONE III             │
         │    ┌───────────────────┐      │
         │    │     ZONE II       │      │
         │    │   ┌───────────┐   │      │
         │    │   │  ZONE I   │   │      │
         │    │   │  ●  ON    │   │      │
         │    │   │  (optic   │   │      │
         │    │   │   nerve)  │   │      │
         │    │   └───────────┘   │      │
         │    └───────────────────┘      │
         │      Nasal                    │
         │            Temporal ──────────│
         └───────────────────────────────┘
```

- **Zone I:** The most posterior retina. A circle centered on the optic nerve with a radius equal to **twice the distance from the optic nerve to the macula**. Disease here carries the highest risk.
- **Posterior Zone II** *(New in ICROP3)*: A refined 2-disc-diameter zone just outside Zone I, identifying higher-risk disease previously mis-classified as Zone II.
- **Zone II:** A ring extending from the edge of Zone I to the **nasal ora serrata**.
- **Zone III:** The remaining outer crescent of temporal retina.
- **Notch** *(New in ICROP3)*: An incursion of disease into a more posterior zone for only 1–2 clock hours.

#### 3.2.2 Stages (Severity of Disease)

| Stage | Name | Description |
|---|---|---|
| **0** | Immature Vasculature | Incomplete retinal vascularization **without ROP** — retina is immature but not diseased |
| **1** | Demarcation Line | A thin, flat white line separating vascular from avascular retina |
| **2** | Ridge | The demarcation line elevates into a **raised ridge** with height and volume |
| **3** | Extraretinal Fibrovascular Proliferation | Abnormal blood vessels and fibrous tissue grow **outward from the ridge into the vitreous** |
| **4A** | Partial Retinal Detachment (extrafoveal) | Tractional or exudative detachment **sparing the fovea** |
| **4B** | Partial Retinal Detachment (foveal) | Tractional or exudative detachment **involving the fovea** |
| **5A** | Total Retinal Detachment (disc visible) | Complete retinal detachment, optic disc still visible |
| **5B** | Total Retinal Detachment (disc not visible) | Complete detachment, optic disc obscured |
| **5C** | Total Retinal Detachment + anterior segment changes | *(New in ICROP3)* — accompanied by anterior segment abnormalities |

#### 3.2.3 Plus Disease & Pre-Plus Disease

- **Plus Disease:** Defined as **severe dilation and tortuosity** of the posterior retinal blood vessels. It is the **primary indicator for treatment necessity** and signifies florid, active disease. Diagnosed by comparing vessel caliber and tortuosity to a standard photograph.

- **Pre-Plus Disease:** Vascular abnormalities (dilation and/or tortuosity) that are **greater than normal but insufficient** to meet the threshold for classic Plus disease. Requires close monitoring and more frequent follow-up.

#### 3.2.4 Aggressive ROP (A-ROP)

Replaces the older term "AP-ROP" (Aggressive Posterior ROP) in ICROP3. The qualifier "Posterior" was **intentionally dropped** because this rapidly progressive, severe form of ROP can occur outside the posterior retina — especially in larger, older infants in developing countries.

**Characteristics:**
- Rapidly progressive, potentially leading to Stage 5 in days
- Severe Plus disease
- Ill-defined networks of flat neovascularization
- **Bypasses classic sequential staging** (Stages 1→2→3)
- Requires **urgent treatment**

### 3.3 Current Clinical Screening Workflow

Based on joint guidelines from the American Academy of Pediatrics (AAP), American Academy of Ophthalmology (AAO), and AAPOS.

> **Citation:** Fierson WM, American Academy of Pediatrics Section on Ophthalmology. Screening Examination of Premature Infants for Retinopathy of Prematurity. *Pediatrics*. 2018;142(6):e20183061.

#### 3.3.1 Screening Criteria

| Criterion | Recommendation |
|---|---|
| Birth Weight | ≤1,500 grams |
| Gestational Age | ≤30 weeks |
| Extended Criteria | 1,500–2,000g or >30 weeks if high-risk (per neonatologist) |

#### 3.3.2 Timing

- **Initial examination:** At **4 weeks chronological age** or **31 weeks postmenstrual age (PMA)**, whichever is **later**
- **Follow-up frequency:** 1–3 weeks depending on findings:
  - Zone I immaturity → **weekly** exams
  - Zone II Stage 2 → every **1–2 weeks**
  - Zone III → every **2–3 weeks**

#### 3.3.3 Examination Method

- **Gold standard:** Binocular Indirect Ophthalmoscopy (BIO) using a 20D or 28D lens, lid speculum, and scleral depressor after pharmacological pupillary dilation
- **Digital imaging:** Wide-field retinal cameras (RetCam, 3nethra neo) increasingly used for documentation and telemedicine

#### 3.3.4 Treatment Decision Pathway

The **ETROP Study** (Early Treatment for Retinopathy of Prematurity Cooperative Group) defined treatment criteria:

> **Citation:** Good WV, Hardy RJ, Dobson V, et al. The incidence and course of retinopathy of prematurity: findings from the Early Treatment for Retinopathy of Prematurity study. *Arch Ophthalmol*. 2003;121(12):1684-94.

| Classification | Criteria | Action |
|---|---|---|
| **Type 1 ROP** (High Risk) | Zone I any stage with Plus disease; Zone I Stage 3 without Plus; Zone II Stage 2/3 with Plus | **Treat immediately** |
| **Type 2 ROP** (Lower Risk) | Zone I Stage 1/2 without Plus; Zone II Stage 3 without Plus | **Observe closely** |

#### 3.3.5 Treatment Options

1. **Laser Photocoagulation:** Ablates avascular retina to reduce VEGF production. Validated by the CRYO-ROP trial (Palmer et al., 1991, *Ophthalmology*).
2. **Anti-VEGF Injections:** Intravitreal bevacizumab or ranibizumab. Less destructive to peripheral vision but requires **extended follow-up** (risk of late reactivation at 50+ weeks PMA).
3. **Vitrectomy / Scleral Buckling:** For Stage 4B/5. Surgical intervention with limited visual outcomes.

---

## 4. Market Research & Competitive Analysis

### 4.1 Existing Hardware/Software Systems

| System | Manufacturer | FOV | Key Features | Est. Price | Limitations |
|---|---|---|---|---|---|
| **RetCam Envision** | Natus/Clarity Medical | 130° | Wide-field imaging, FA, DICOM, telemedicine | ~$100,000+ | Extremely expensive, bulky, contact-based |
| **Phoenix ICON** | Phoenix Tech Group | 100° | Direct Illumination™, scatter-free, cart/portable | Premium tier | Lower FOV than RetCam, contact-based |
| **3nethra neo** | Forus Health | 120–150° | 300g handpiece, portable, cloud telemedicine (NeoCare) | Affordable (relative) | No built-in AI, contact-based |
| **PanoCam Pro/Solo** | Visunex Medical | 130° | Wireless handheld, 8–13MP, auto-montage | Custom | Relies on hospital Wi-Fi |

> **Key Observation:** All major hardware systems focus on **image capture**. None provide integrated AI-based diagnostic assistance or automated reporting. Grading is performed by remote human experts via telemedicine or in-person examination.

### 4.2 AI-Based ROP Screening Research Tools

| Tool | Developers | Architecture | Status | Offline? |
|---|---|---|---|---|
| **i-ROP DL** | Campbell et al. (i-ROP Consortium) | Deep learning for Plus disease & Type 1 ROP | FDA Breakthrough Device Designation | ❌ Cloud/research |
| **DeepROP** | Academic research | Two-stage CNN (Inception-BN): Id-Net + Gr-Net | Research | ❌ Research only |
| **KIDROP** | Narayana Nethralaya, India | Human telemedicine + STAT scoring algorithm | Active clinical use | ❌ Requires internet |
| **IDx-DR** *(reference)* | Digital Diagnostics | Autonomous diabetic retinopathy screening | **FDA-cleared** (2018) | ❌ Cloud |

### 4.3 Published AI Performance Metrics

| System | Task | AUC/AUROC | Sensitivity | Specificity | Source |
|---|---|---|---|---|---|
| i-ROP DL | Type 1 ROP Detection | 0.960–0.980 | 94.0–100% | 78.0–79.0% | Campbell et al. |
| i-ROP DL | Plus Disease Detection | 0.989 | High | Variable | Campbell et al. |
| DeepROP | ROP Identification | N/A | 96.6% | 99.3% | Published research |
| DeepROP | Severe ROP Grading | N/A | 88.4% | 92.3% | Published research |

### 4.4 Gap Analysis

> [!IMPORTANT]
> **As of mid-2026, NO autonomous AI software for ROP screening is FDA-cleared or CE-marked for commercial diagnostic use.**

**Critical Market Gaps Identified:**

| Gap | Current Reality | ROP-Sight Pro Solution |
|---|---|---|
| **Cost barrier** | RetCam ~$100K+; telemedicine requires infrastructure | Software-only, runs on standard desktops |
| **Connectivity dependency** | All AI tools require cloud/internet | Fully offline operation |
| **Specialist bottleneck** | Telemedicine still requires remote expert | AI-assisted triage reduces specialist burden |
| **No edge AI** | AI models are cloud-dependent research tools | Local model inference (CPU or GPU) |
| **No integrated reporting** | Reports are manual or basic DICOM | Professional PDF with AI findings + notes |
| **No local patient database** | Separate EMR/PACS required | Built-in encrypted local database |

**Market Positioning:** ROP-Sight Professional operates as a **"last mile" solution** — a technician captures images using any available camera, feeds them into the offline desktop tool, and the AI instantly highlights at-risk infants. Only flagged severe cases are queued for specialist review, reducing specialist fatigue by up to **80%** and enabling targeted telemedicine.

---

## 5. Product Vision & Scope

### 5.1 Product Definition

> **ROP-Sight Professional** is an offline Windows desktop application that assists healthcare professionals in screening premature infants for Retinopathy of Prematurity using AI-powered image analysis, professional reporting, and local patient data management.

**ROP-Sight Professional is:**
- ✅ An offline desktop application
- ✅ An AI-assisted (decision support) screening tool
- ✅ A professional report generator
- ✅ A local patient database
- ✅ A clinical workflow tool

**ROP-Sight Professional is NOT:**
- ❌ A website or web platform
- ❌ A hospital management system
- ❌ An autonomous diagnostic device
- ❌ A replacement for clinical judgment
- ❌ An online/cloud-dependent platform

### 5.2 Primary Users

| User Role | Use Case |
|---|---|
| **Ophthalmologist** | Review AI findings, confirm diagnosis, add notes, generate reports |
| **NICU Doctor / Neonatologist** | Initial screening, triage, identify infants needing specialist referral |
| **ROP Specialist** | Detailed analysis, treatment planning, follow-up management |
| **Trained Healthcare Worker / Technician** | Image capture and loading, initial AI-assisted triage |

### 5.3 Deployment Environments

| Environment | Internet | Use Case |
|---|---|---|
| Urban Eye Hospital | Available | Full features, optional cloud backup |
| NICU (urban/suburban) | Variable | Offline screening + optional sync |
| Rural Hospital / Health Center | None/minimal | Fully offline operation |
| Mobile Screening Camp | None | Laptop-based field screening |

### 5.4 Internet Connectivity Policy

| Feature | Internet Required? |
|---|---|
| Image loading & analysis | ❌ No |
| AI screening & classification | ❌ No |
| Report generation & export | ❌ No |
| Patient database operations | ❌ No |
| Software updates | ✅ Optional |
| Model updates | ✅ Optional |
| Cloud backup synchronization | ✅ Optional |
| Telemedicine referral upload | ✅ Optional (v2+) |

---

## 6. Complete User Workflow

### 6.1 Primary Workflow Diagram

```
┌──────────────────────────────────────────────────────────────────┐
│                    ROP-SIGHT PROFESSIONAL                         │
│                    Complete User Workflow                         │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────┐                                                 │
│  │ Application  │                                                │
│  │   Starts     │                                                │
│  └──────┬──────┘                                                 │
│         ▼                                                        │
│  ┌─────────────┐     ┌──────────────┐                            │
│  │   Login      │────▶│  Dashboard   │                           │
│  │ (optional)   │     │  Home Screen │                           │
│  └─────────────┘     └──────┬───────┘                            │
│                             │                                    │
│              ┌──────────────┼──────────────┐                     │
│              ▼              ▼              ▼                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │
│  │ New Patient   │  │ Open Patient │  │  Patient     │           │
│  │ Registration  │  │ (Search/     │  │  Browser     │           │
│  │              │  │  Browse)     │  │  (List)      │           │
│  └──────┬───────┘  └──────┬───────┘  └──────────────┘           │
│         │                 │                                      │
│         └────────┬────────┘                                      │
│                  ▼                                                │
│  ┌───────────────────────┐                                       │
│  │  Patient Workspace     │                                      │
│  │  (Demographics +       │                                      │
│  │   Session History)     │                                      │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Load Retinal Images   │◀── File Browser / Drag-Drop         │
│  │  (Left Eye / Right Eye)│◀── Camera Import (USB)              │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Automatic Image       │                                      │
│  │  Quality Assessment    │──▶ Pass ✅ / Fail ❌ / Warning ⚠️    │
│  │  (Blur, Exposure,      │                                      │
│  │   FOV, Artifacts)      │                                      │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  AI Analysis           │                                      │
│  │  ┌─────────────────┐  │                                       │
│  │  │ ROP Stage (0-5) │  │                                       │
│  │  │ Zone (I/II/III) │  │                                       │
│  │  │ Plus Disease    │  │                                       │
│  │  │ Confidence %    │  │                                       │
│  │  │ Priority Level  │  │                                       │
│  │  └─────────────────┘  │                                       │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Explainability View   │                                      │
│  │  • Grad-CAM++ Heatmap  │                                      │
│  │  • Highlighted regions │                                      │
│  │  • Confidence breakdown│                                      │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Doctor Notes           │                                     │
│  │  • Clinical observations│                                     │
│  │  • Confirm/modify AI   │                                      │
│  │  • Add annotations     │                                      │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Follow-up              │                                     │
│  │  Recommendation         │                                     │
│  │  • Next exam date       │                                     │
│  │  • Treatment suggestion │                                     │
│  │  • Referral flag        │                                     │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Professional Report    │                                     │
│  │  Generation             │                                     │
│  │  • Preview              │                                     │
│  │  • Export PDF            │                                    │
│  │  • Print                │                                     │
│  └──────────┬────────────┘                                       │
│             ▼                                                    │
│  ┌───────────────────────┐                                       │
│  │  Save Patient Record   │                                      │
│  │  (Auto-saved to local  │                                      │
│  │   encrypted database)  │                                      │
│  └────────────────────────┘                                      │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 6.2 Workflow States & Transitions

| Step | Input | Process | Output | Next Step |
|---|---|---|---|---|
| 1. Login | Username/Password | Local authentication (Argon2id hash) | Session token | Dashboard |
| 2. Patient Selection | New/Search/Browse | Create or retrieve patient record | Patient workspace | Image Loading |
| 3. Image Loading | JPEG/PNG/TIFF/BMP files | File validation, metadata extraction | Image queue | Quality Assessment |
| 4. Quality Assessment | Loaded images | CNN-based IQA + heuristic checks | Quality score + pass/fail | AI Analysis |
| 5. AI Analysis | Validated images | Model inference (EfficientNet-B0) | Stage, Zone, Plus, Confidence | Explainability |
| 6. Explainability | AI predictions | Grad-CAM++ generation | Heatmap overlay | Doctor Review |
| 7. Doctor Notes | AI results + heatmap | Clinician review and annotation | Confirmed diagnosis + notes | Follow-up |
| 8. Follow-up | Diagnosis | Rule-based recommendation engine | Next exam date, treatment flag | Report |
| 9. Report | All session data | PDF generation (ReportLab) | Professional PDF report | Save/Export |
| 10. Save | Complete session | Database write + file storage | Encrypted local records | Dashboard |

---

## 7. Functional Requirements

### 7.1 Core Functional Requirements

| ID | Requirement | Priority | Description |
|---|---|---|---|
| FR-001 | User Authentication | Medium | Local username/password authentication with role-based access (Admin, Doctor, Technician) |
| FR-002 | Patient Registration | High | Create, edit, search, and browse patient records with demographics and medical history |
| FR-003 | Image Import | High | Load retinal images from file system (JPEG, PNG, TIFF, BMP) via file browser or drag-and-drop |
| FR-004 | Camera Import | Medium | Direct import from USB-connected imaging devices |
| FR-005 | Image Quality Assessment | High | Automated assessment of image quality (blur, exposure, FOV, artifacts) with pass/fail/warning |
| FR-006 | AI-Assisted Screening | High | Automated ROP classification: Stage (0–5), Zone (I/II/III), Plus Disease status |
| FR-007 | Confidence Scoring | High | Probability/confidence score for each AI prediction |
| FR-008 | Priority Classification | High | Automated urgency level: Normal / Watch / Urgent / Critical |
| FR-009 | Explainable AI Visualization | High | Grad-CAM++ heatmap overlay showing regions driving AI decision |
| FR-010 | Professional Image Viewer | High | Zoom, pan, rotate, brightness/contrast, histogram, channel view, measurement tools |
| FR-011 | Multi-Image Comparison | Medium | Side-by-side comparison of left eye vs. right eye, current vs. previous sessions |
| FR-012 | Doctor Notes & Annotations | High | Free-text clinical notes, confirm/modify AI findings, draw annotations on images |
| FR-013 | Follow-up Recommendations | High | Rule-based follow-up scheduling based on diagnosis (per ETROP guidelines) |
| FR-014 | PDF Report Generation | High | Professional, medical-grade PDF report with all findings, images, heatmaps, notes |
| FR-015 | Report Printing | Medium | Direct print from application |
| FR-016 | Patient History | High | View all previous screening sessions, track disease progression over time |
| FR-017 | Session Management | High | Create, edit, and review screening sessions per patient |
| FR-018 | Data Export | Medium | Export patient data, reports, and images in standard formats |
| FR-019 | Batch Processing | Low | Process multiple images/patients in sequence |
| FR-020 | Settings Management | Medium | Configure hospital info, logo, AI thresholds, display preferences |

### 7.2 Follow-up Recommendation Rules

Based on AAP/AAO guidelines and the ETROP study:

| Finding | Follow-up Interval | Action |
|---|---|---|
| Immature retina, no ROP, Zone I | 1 week | Close monitoring |
| Immature retina, no ROP, Zone II | 2 weeks | Standard monitoring |
| Stage 1 or 2, Zone II, no Plus | 2 weeks | Standard monitoring |
| Stage 3, Zone II, no Plus | 1 week | Watch closely |
| Stage 1/2, Zone I, no Plus | 1 week | Watch closely |
| Any Stage with Plus disease (Type 1) | **Immediate** | **Urgent treatment referral** |
| A-ROP | **Immediate** | **Emergency treatment referral** |

---

## 8. Non-Functional Requirements

| ID | Category | Requirement | Target |
|---|---|---|---|
| NFR-001 | **Performance** | Application startup time | < 3 seconds |
| NFR-002 | **Performance** | AI model loading time | < 5 seconds (async during startup) |
| NFR-003 | **Performance** | Single image inference (CPU) | < 1 second |
| NFR-004 | **Performance** | Single image inference (GPU) | < 100 milliseconds |
| NFR-005 | **Performance** | Report generation | < 2 seconds |
| NFR-006 | **Performance** | Database query response | < 50 milliseconds |
| NFR-007 | **Availability** | Offline operation | 100% core functionality without internet |
| NFR-008 | **Reliability** | Data integrity | Zero data loss during crashes (WAL mode) |
| NFR-009 | **Scalability** | Patient capacity | 10,000+ patients per installation |
| NFR-010 | **Security** | Database encryption | AES-256 via SQLCipher |
| NFR-011 | **Security** | Image encryption at rest | AES-GCM encryption |
| NFR-012 | **Security** | Password hashing | Argon2id |
| NFR-013 | **Security** | Auto-logoff | Configurable idle timeout (default: 15 min) |
| NFR-014 | **Security** | Audit logging | All access, modifications, and exports logged |
| NFR-015 | **Usability** | Learning curve | Productive use within 30 minutes of training |
| NFR-016 | **Portability** | OS support | Windows 10/11 (64-bit) primary; macOS/Linux future |
| NFR-017 | **Storage** | Per-patient storage | ~20–30 MB per screening session |
| NFR-018 | **Storage** | Total capacity | Supports 1,000+ patients (< 100 GB) |
| NFR-019 | **Compatibility** | Image formats | JPEG, PNG, TIFF, BMP (DICOM future) |
| NFR-020 | **Maintainability** | Modular architecture | Plugin-based model and report system |

---

## 9. Image Processing Pipeline

### 9.1 Pipeline Overview

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│ Raw Image   │───▶│ Validation  │───▶│ Preprocess  │───▶│ Quality     │
│ Input       │    │ & Metadata  │    │ Pipeline    │    │ Assessment  │
└─────────────┘    └─────────────┘    └──────┬──────┘    └──────┬──────┘
                                             │                  │
                                             ▼                  ▼
                                      ┌─────────────┐    ┌─────────────┐
                                      │ Model-Ready │    │ Quality     │
                                      │ Tensor      │    │ Score/Flag  │
                                      └──────┬──────┘    └─────────────┘
                                             │
                                             ▼
                                      ┌─────────────┐
                                      │ AI Model    │
                                      │ Inference   │
                                      └─────────────┘
```

### 9.2 Step-by-Step Pipeline

#### Step 1: Image Validation & Metadata Extraction
- Validate file format (JPEG, PNG, TIFF, BMP)
- Extract EXIF/metadata (capture device, timestamp, resolution)
- Verify minimum resolution (≥640×480 pixels)
- Check file integrity (non-corrupt, complete read)

#### Step 2: Field-of-View (FOV) Detection & Auto-Cropping
- Detect the circular retinal field aperture against the black background
- Apply Hough Circle Transform or contour detection to isolate the FOV
- Crop to the bounding rectangle of the detected circle
- Generate a circular binary mask for subsequent operations

**Implementation:** OpenCV `cv2.HoughCircles()` or `cv2.findContours()` on a thresholded grayscale image.

#### Step 3: Green Channel Extraction
- Retinal vasculature is most visible in the **green channel** of RGB images
- Extract the green channel for vessel-focused analysis
- Retain the full RGB image for display and color-based features

**Rationale:** The green channel provides the highest contrast between blood vessels and the retinal background, critical for Plus Disease assessment (vessel tortuosity and dilation).

#### Step 4: Illumination Correction
- RetCam images frequently exhibit non-uniform illumination
- Apply **background estimation** using a large Gaussian filter (σ ≈ image_width / 30)
- Subtract the estimated background to normalize illumination

**Formula:** `corrected = original - gaussian_blur(original, large_kernel) + mean(original)`

#### Step 5: CLAHE (Contrast Limited Adaptive Histogram Equalization)
- Apply CLAHE to enhance local contrast — critical for vessel visibility
- **Recommended parameters for retinal images:**
  - Tile grid size: **8×8**
  - Clip limit: **2.0**
- Apply to each channel independently (or to luminance channel in LAB color space)

**Implementation:** `cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))`

#### Step 6: Noise Removal
- Apply **median filtering** (kernel size 3 or 5) for salt-and-pepper noise
- Apply **bilateral filtering** for edge-preserving smoothing
- Avoid over-smoothing that would erase fine vascular details

#### Step 7: Image Resizing & Normalization
- Resize to model input dimensions (e.g., **224×224** for EfficientNet-B0)
- Maintain aspect ratio using **zero-padding** (black fill in masked areas)
- Apply **zero-mean unit-variance normalization** using ImageNet statistics:
  - Mean: [0.485, 0.456, 0.406]
  - Std: [0.229, 0.224, 0.225]

### 9.3 Image Quality Assessment (IQA)

Automated quality assessment before AI analysis prevents unreliable predictions on ungradable images.

| Quality Metric | Method | Threshold |
|---|---|---|
| **Blur Detection** | Variance of Laplacian | < 100 → blurry |
| **Exposure Assessment** | Mean pixel intensity of ROI | < 30 (dark) or > 230 (overexposed) |
| **FOV Completeness** | Detected circle area vs. expected | < 60% → insufficient FOV |
| **Artifact Detection** | Edge density + saturation analysis | High artifact score → reject |
| **Overall Quality Score** | Weighted composite (0–100) | < 40 → Fail, 40–70 → Warning, > 70 → Pass |

> [!NOTE]
> A **CNN-based IQA model** (trained on labeled good/poor quality retinal images) can complement heuristic methods for more robust quality assessment. This can be a lightweight separate model (e.g., MobileNet-V3) running before the primary ROP classifier.

---

## 10. AI Research & Model Selection

### 10.1 Model Architecture Comparison

| Model | Parameters | ImageNet Top-1 | CPU Inference Speed | GPU/Memory Req. | Medical Imaging Perf. | Desktop Suitability | Transfer Learning (Small Data) |
|---|---|---|---|---|---|---|---|
| **EfficientNet-B0** | ~5.3M | ~77.1% | ⭐ Very Fast | Low | ⭐ Excellent | ⭐ High | ⭐ Excellent |
| **EfficientNetV2-S** | ~21.5M | ~83.9% | Fast | Moderate | ⭐ Excellent | High | ⭐ Excellent |
| **ConvNeXt-Tiny** | ~28.6M | ~82.1% | Fast | Moderate | Very Good | Medium-High | Very Good |
| **DenseNet-121** | ~8.0M | ~75.0% | Moderate | Low | ⭐ Excellent | High | ⭐ Excellent |
| **ViT-B/16** | ~86.0M | 81–84% | ❌ Slow | ❌ High | Good (needs large data) | ❌ Low | ❌ Poor |
| **Swin-T** | ~28.0M | ~81.3% | Moderate | Moderate | Very Good | Medium | Good |
| **ResNet-50** | ~25.6M | 76–80% | Fast | Moderate | Standard baseline | High | Very Good |

### 10.2 Model Recommendation

> [!IMPORTANT]
> **Primary Recommendation: EfficientNet-B0**

**Justification:**

1. **Smallest footprint** (~5.3M parameters, ~20 MB model file) — ideal for offline desktop deployment without GPU
2. **Fastest CPU inference** — critical for resource-constrained hospital computers
3. **Excellent transfer learning** on small medical datasets — low overfitting due to compact architecture
4. **Proven track record** in medical imaging — widely used as backbone in published retinal disease classification studies
5. **ONNX Runtime compatible** — enables optimized CPU inference with AVX2 acceleration

**Secondary Recommendation: EfficientNetV2-S** — if deployment target has GPU support and higher accuracy is needed (5-7% ImageNet gain over B0). Optimized training pipeline with progressive learning further reduces overfitting on small datasets.

### 10.3 Model Architecture Details

**EfficientNet-B0 Architecture:**
- Compound scaling method (scales depth, width, and resolution uniformly)
- Mobile Inverted Bottleneck Convolution (MBConv) blocks
- Squeeze-and-Excitation (SE) attention
- Input resolution: 224×224
- 5.3M parameters
- ~390M FLOPs

**Deployment Format:** ONNX (Open Neural Network Exchange)
- Enables inference via **ONNX Runtime** with hardware-specific optimizations
- CPU: AVX2/AVX-512 acceleration
- GPU: CUDA/TensorRT acceleration (optional)
- Eliminates PyTorch/TensorFlow runtime dependency in production

### 10.4 Multi-Task Learning Architecture

The AI system should perform **three classification tasks** from a single image:

```
                    ┌──────────────────┐
                    │  EfficientNet-B0 │
                    │  (Backbone)      │
                    └────────┬─────────┘
                             │
                    ┌────────┴─────────┐
                    │  Global Average   │
                    │  Pooling          │
                    └────────┬─────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
     ┌────────▼──────┐ ┌────▼─────┐ ┌──────▼──────┐
     │ ROP Stage     │ │ Plus     │ │ Zone        │
     │ Classifier    │ │ Disease  │ │ Classifier  │
     │ (6 classes:   │ │ (3 cls:  │ │ (3 classes: │
     │  Stage 0-5)   │ │  No/Pre/ │ │  I/II/III)  │
     │               │ │  Plus)   │ │             │
     └───────────────┘ └──────────┘ └─────────────┘
```

### 10.5 Priority Classification Logic

Post-inference, a **rule-based priority engine** combines AI outputs:

| Priority | Criteria | Color | Action |
|---|---|---|---|
| 🟢 **Normal** | Stage 0, No Plus, Zone II/III | Green | Routine follow-up |
| 🟡 **Watch** | Stage 1-2, Pre-Plus, Zone II | Yellow | Close monitoring |
| 🟠 **Urgent** | Stage 3 Zone II, or any Zone I without Plus | Orange | Specialist referral |
| 🔴 **Critical** | Any Plus disease, Stage 4-5, A-ROP pattern | Red | Immediate treatment referral |

---

## 11. Explainable AI (XAI)

### 11.1 Method Comparison

| Method | Mechanism | Compute Cost | Medical Fidelity | Clinician Interpretability |
|---|---|---|---|---|
| **Grad-CAM** | Gradient-weighted class activation mapping | ⭐ Low | Good (but coarse) | ⭐ High |
| **Grad-CAM++** | Improved weighting for multiple features | ⭐ Low | ⭐ Better for multi-object | ⭐ High |
| **Score-CAM** | Activation mask perturbation (gradient-free) | Moderate | ⭐ High (noise-resistant) | ⭐ High |
| **Integrated Gradients** | Path-integral of gradients | ❌ High | Very High (pixel-level) | Medium |
| **Saliency Maps** | Raw input gradients | Very Low | ❌ Low (unreliable) | ❌ Low |
| **LIME** | Local perturbation approximation | ❌ High | Medium (unstable) | Medium |

### 11.2 Recommendation

> **Primary: Grad-CAM++** for real-time visual feedback during screening workflow.  
> **Secondary: Score-CAM** for detailed analysis mode (gradient-free, more robust to noise — important for noisy RetCam images).

### 11.3 Implementation in Software

The XAI visualization should appear as an **overlay toggle** in the Image Viewer:

```
┌──────────────────────────────────────────────────────────┐
│  Image Viewer                                    [⚙️]    │
│ ┌────────────────────┐  ┌────────────────────┐          │
│ │                    │  │                    │          │
│ │   Original Image   │  │  AI Heatmap        │          │
│ │                    │  │  Overlay           │          │
│ │                    │  │  🔴🟠🟡🟢          │          │
│ │                    │  │                    │          │
│ └────────────────────┘  └────────────────────┘          │
│                                                          │
│  [Original] [Heatmap] [Overlay] [Split View]   Opacity ──│
│                                                          │
│  🔴 High attention (potential pathology detected)        │
│  🟡 Moderate attention                                   │
│  🟢 Low attention (normal tissue)                        │
└──────────────────────────────────────────────────────────┘
```

**Color Scale:** Jet colormap (blue → green → yellow → red) overlaid on the original image with adjustable opacity (0–100%).

**Clinical Interpretation Aid:**
- Red/warm regions = areas the AI focused on most for its prediction
- Doctors can verify if the AI is "looking at" the right anatomical features
- If heatmap highlights irrelevant areas → flag for lower confidence

---

## 12. Dataset Research

### 12.1 Available Public Datasets

| Dataset | Size | Labels | Access |
|---|---|---|---|
| **Ostrava ROP Dataset** | ~6,004 images from 188 newborns | ROP staging, Plus disease | Public (upon request) |
| **Macretina Dataset** | 1,432 expert-annotated images | Ridge detection, optic disc, vessels | Public |
| **Kaggle ROP Collections** | Variable (500–3,000) | Binary (ROP/No ROP), multi-class | Public |
| **HVDROPDB** | Curated multi-source | Various ROP annotations | Public (upon request) |

### 12.2 Published Dataset Sizes in Key Studies

| Study | Dataset Size | Source |
|---|---|---|
| i-ROP DL (Campbell et al.) | 5,511 images | Multi-center clinical trial |
| DeepROP | ~36,000+ images (proprietary) | Hospital collaborations |
| KIDROP | 168,000+ images (not public) | Narayana Nethralaya telegrading |

### 12.3 Data Augmentation Strategies

Given the small size of typical ROP datasets, aggressive data augmentation is critical:

| Technique | Description | Rationale |
|---|---|---|
| **Geometric Transforms** | Rotation (0–360°), horizontal/vertical flip, scaling (0.8–1.2×) | Retinal orientation varies |
| **Color Jittering** | Random brightness (±20%), contrast (±20%), saturation (±10%) | Camera/lighting variation |
| **Elastic Deformation** | Slight random warping | Simulate anatomical variation |
| **Mixup / CutMix** | Blend or splice training images | Regularization, prevents overfitting |
| **Random Erasing** | Occlude random patches | Robustness to artifacts/reflections |

### 12.4 Synthetic Data Generation

- **GANs** (e.g., StyleGAN2-ADA) can generate realistic synthetic retinal images for data augmentation
- **Diffusion Models** are increasingly used to synthesize ROP images while balancing class distribution
- **Key benefit:** Generate more "Plus disease" and "Stage 3+" samples to address severe class imbalance
- **Privacy advantage:** Synthetic data does not contain real patient information

---

## 13. Desktop Software Architecture

### 13.1 High-Level Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                    ROP-SIGHT PROFESSIONAL                         │
│                    Application Architecture                       │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐    │
│  │                    PRESENTATION LAYER                     │    │
│  │                    (PySide6 / Qt)                         │    │
│  │                                                          │    │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ │    │
│  │  │Home    │ │Patient │ │Image   │ │Report  │ │Settings│ │    │
│  │  │Screen  │ │Browser │ │Viewer  │ │Gen     │ │Panel   │ │    │
│  │  └────────┘ └────────┘ └────────┘ └────────┘ └────────┘ │    │
│  └──────────────────────────┬───────────────────────────────┘    │
│                             │                                    │
│  ┌──────────────────────────▼───────────────────────────────┐    │
│  │                    BUSINESS LOGIC LAYER                    │    │
│  │                                                          │    │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐   │    │
│  │  │Patient   │ │Session   │ │Analysis  │ │Report    │   │    │
│  │  │Manager   │ │Manager   │ │Engine    │ │Engine    │   │    │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘   │    │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐               │    │
│  │  │Auth      │ │Audit     │ │Follow-up │               │    │
│  │  │Service   │ │Logger    │ │Rules     │               │    │
│  │  └──────────┘ └──────────┘ └──────────┘               │    │
│  └──────────────────────────┬───────────────────────────────┘    │
│                             │                                    │
│  ┌──────────────────────────▼───────────────────────────────┐    │
│  │                    AI / ML LAYER                           │    │
│  │                                                          │    │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐    │    │
│  │  │Image         │ │ROP           │ │XAI           │    │    │
│  │  │Preprocessing │ │Classifier    │ │(Grad-CAM++)  │    │    │
│  │  │Pipeline      │ │(EfficientNet)│ │Heatmap Gen   │    │    │
│  │  └──────────────┘ └──────────────┘ └──────────────┘    │    │
│  │  ┌──────────────┐ ┌──────────────┐                     │    │
│  │  │Image Quality │ │Priority      │                     │    │
│  │  │Assessment    │ │Classification│                     │    │
│  │  └──────────────┘ └──────────────┘                     │    │
│  └──────────────────────────┬───────────────────────────────┘    │
│                             │                                    │
│  ┌──────────────────────────▼───────────────────────────────┐    │
│  │                    DATA LAYER                              │    │
│  │                                                          │    │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐    │    │
│  │  │SQLite +      │ │Image File    │ │Configuration │    │    │
│  │  │SQLCipher     │ │Storage       │ │Store         │    │    │
│  │  │(Encrypted DB)│ │(AES-GCM)     │ │(JSON/INI)    │    │    │
│  │  └──────────────┘ └──────────────┘ └──────────────┘    │    │
│  └──────────────────────────────────────────────────────────┘    │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 13.2 Directory Structure

```
ROP-Sight-Professional/
├── src/
│   ├── main.py                      # Application entry point
│   ├── ui/                          # Presentation layer
│   │   ├── main_window.py
│   │   ├── screens/
│   │   │   ├── home_screen.py
│   │   │   ├── patient_browser.py
│   │   │   ├── patient_workspace.py
│   │   │   ├── image_viewer.py
│   │   │   ├── ai_results.py
│   │   │   ├── report_preview.py
│   │   │   └── settings_screen.py
│   │   ├── widgets/
│   │   │   ├── image_canvas.py
│   │   │   ├── thumbnail_strip.py
│   │   │   ├── heatmap_overlay.py
│   │   │   ├── confidence_gauge.py
│   │   │   └── priority_badge.py
│   │   ├── dialogs/
│   │   │   ├── login_dialog.py
│   │   │   ├── patient_dialog.py
│   │   │   └── export_dialog.py
│   │   └── resources/
│   │       ├── styles.qss
│   │       ├── icons/
│   │       └── fonts/
│   ├── core/                        # Business logic layer
│   │   ├── patient_manager.py
│   │   ├── session_manager.py
│   │   ├── report_engine.py
│   │   ├── followup_rules.py
│   │   ├── auth_service.py
│   │   └── audit_logger.py
│   ├── ai/                          # AI/ML layer
│   │   ├── preprocessing.py
│   │   ├── quality_assessment.py
│   │   ├── rop_classifier.py
│   │   ├── xai_engine.py
│   │   └── priority_engine.py
│   ├── data/                        # Data layer
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── migrations/
│   │   └── encryption.py
│   └── utils/
│       ├── config.py
│       ├── constants.py
│       └── helpers.py
├── models/                          # AI model files
│   ├── rop_classifier_v1.onnx
│   └── iqa_model_v1.onnx
├── resources/
│   ├── report_templates/
│   ├── sample_images/
│   └── default_config.json
├── data/                            # Local data storage
│   ├── rop_sight.db                 # SQLCipher encrypted
│   ├── images/                      # AES-GCM encrypted images
│   └── reports/                     # Generated PDFs
├── tests/
│   ├── test_preprocessing.py
│   ├── test_classifier.py
│   └── test_report_engine.py
├── requirements.txt
├── setup.py
└── README.md
```

### 13.3 Threading Model

```
┌─────────────────┐
│   Main Thread    │ ← UI rendering (PySide6 event loop)
│   (Qt Event Loop)│    NEVER blocks on computation
└────────┬────────┘
         │
    ┌────┴────────────────────────────────┐
    │         QThreadPool                  │
    ├──────────────┬──────────────────────┤
    │  Worker 1:   │  Worker 2:           │
    │  AI Inference│  Image Preprocessing │
    │  (async)     │  (async)             │
    ├──────────────┼──────────────────────┤
    │  Worker 3:   │  Worker 4:           │
    │  Report Gen  │  Database Operations │
    │  (async)     │  (async)             │
    └──────────────┴──────────────────────┘
```

All heavy computation runs in background threads via `QThreadPool` / `QRunnable`, emitting **Qt Signals** back to the main thread for UI updates. This ensures the UI remains responsive during:
- Model loading and inference
- Image preprocessing
- Report generation
- Bulk data operations

---

## 14. UI/UX Design — Screen Specifications

### 14.1 Design Philosophy

- **Dark theme** as default — reduces eye strain in dimly-lit clinical environments (operating rooms, NICUs)
- **High contrast** — critical information (priority badges, confidence scores) must be instantly visible
- **Minimal clicks** — primary workflow achievable in ≤7 clicks from login to report
- **Professional appearance** — medical-grade look and feel, not a "tech demo"
- **Accessibility** — support for 125% and 150% DPI scaling

### 14.2 Screen Inventory

#### Screen 1: Home Dashboard
```
┌──────────────────────────────────────────────────────────────────┐
│  ROP-SIGHT PROFESSIONAL                    Dr. [Name] │ ⚙️ │ 🔒 │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌───────────────┐  ┌───────────────┐  ┌───────────────┐       │
│  │  📋 NEW       │  │  🔍 OPEN      │  │  📂 BROWSE    │       │
│  │  PATIENT      │  │  PATIENT      │  │  ALL PATIENTS │       │
│  │               │  │               │  │               │       │
│  └───────────────┘  └───────────────┘  └───────────────┘       │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  RECENT PATIENTS                                          │   │
│  ├──────────┬──────────┬──────────┬──────────┬──────────────┤   │
│  │ Name     │ Last Seen│ Status   │ Priority │ Action       │   │
│  ├──────────┼──────────┼──────────┼──────────┼──────────────┤   │
│  │ Baby A   │ Today    │ Screened │ 🟠 Urgent│ [Open]       │   │
│  │ Baby B   │ Today    │ Pending  │ 🟡 Watch │ [Open]       │   │
│  │ Baby C   │ Jul 28   │ Complete │ 🟢 Normal│ [Open]       │   │
│  └──────────┴──────────┴──────────┴──────────┴──────────────┘   │
│                                                                  │
│  ┌────────────────────────┐  ┌────────────────────────┐        │
│  │  📊 TODAY'S STATISTICS  │  │  ⏰ UPCOMING FOLLOW-UPS │        │
│  │  Screened: 8            │  │  Baby A — Due Tomorrow │        │
│  │  Urgent: 2              │  │  Baby D — Due Jul 30   │        │
│  │  Reports: 5             │  │  Baby E — Due Aug 2    │        │
│  └────────────────────────┘  └────────────────────────┘        │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

#### Screen 2: Patient Browser
```
┌──────────────────────────────────────────────────────────────────┐
│  ◀ Back │ PATIENT BROWSER                        [🔍 Search...] │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Filter: [All ▼] [Priority ▼] [Date Range ▼]  [+ New Patient]  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ ID    │ Name     │ DOB      │ GA   │ BW    │ Last     │ P │   │
│  ├───────┼──────────┼──────────┼──────┼───────┼──────────┼───┤   │
│  │ P-001 │ Baby Arj │ Jul 15   │ 28w  │ 1100g │ Jul 30   │ 🔴│   │
│  │ P-002 │ Baby Riya│ Jul 18   │ 32w  │ 1450g │ Jul 29   │ 🟡│   │
│  │ P-003 │ Baby Kav │ Jul 10   │ 26w  │ 890g  │ Jul 28   │ 🟢│   │
│  │ P-004 │ Baby Dev │ Jul 20   │ 29w  │ 1200g │ Jul 27   │ 🟠│   │
│  └───────┴──────────┴──────────┴──────┴───────┴──────────┴───┘   │
│                                                                  │
│  Showing 1-4 of 247 patients               [◀ 1 2 3 ... 62 ▶] │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

#### Screen 3: Patient Workspace
```
┌──────────────────────────────────────────────────────────────────┐
│  ◀ Back │ PATIENT: Baby Arjun │ ID: P-001 │ 🔴 CRITICAL        │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌── Demographics ──────────┐  ┌── Medical Info ──────────────┐ │
│  │ Name: Baby Arjun         │  │ GA: 28 weeks                 │ │
│  │ DOB: July 15, 2026       │  │ Birth Weight: 1,100g         │ │
│  │ Gender: Male             │  │ Current PMA: 32 weeks        │ │
│  │ Parent: Ms. Sharma       │  │ Oxygen Therapy: Yes          │ │
│  └──────────────────────────┘  └──────────────────────────────┘ │
│                                                                  │
│  ┌── Screening History ─────────────────────────────────────┐   │
│  │ Session   │ Date     │ Finding          │ Priority│Action │   │
│  ├───────────┼──────────┼──────────────────┼─────────┼───────┤   │
│  │ S-003     │ Jul 30   │ Stage 2, Zone II │ 🟡 Watch│[View] │   │
│  │ S-002     │ Jul 23   │ Stage 1, Zone II │ 🟢 Norm │[View] │   │
│  │ S-001     │ Jul 18   │ Immature, No ROP │ 🟢 Norm │[View] │   │
│  └───────────┴──────────┴──────────────────┴─────────┴───────┘   │
│                                                                  │
│  [+ New Screening Session]  [📄 Generate Report]  [📤 Export]   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

#### Screen 4: AI Results Panel
```
┌──────────────────────────────────────────────────────────────────┐
│  AI ANALYSIS RESULTS — Session S-003                             │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌── LEFT EYE (OS) ──────────────────────────────────────────┐  │
│  │                                                            │  │
│  │  ┌──────────────┐  ┌──────────────┐   ROP Stage: 2       │  │
│  │  │              │  │              │   Zone: II            │  │
│  │  │  Original    │  │  Heatmap     │   Plus Disease: No    │  │
│  │  │  Image       │  │  Overlay     │   Pre-Plus: Yes ⚠️    │  │
│  │  │              │  │              │   Confidence: 87%     │  │
│  │  │              │  │              │   Priority: 🟡 WATCH  │  │
│  │  └──────────────┘  └──────────────┘                       │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌── RIGHT EYE (OD) ─────────────────────────────────────────┐  │
│  │  [Similar layout for right eye]                            │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌── DOCTOR NOTES ────────────────────────────────────────────┐  │
│  │  [                                                        ]│  │
│  │  [  Free text clinical observations...                    ]│  │
│  │  [                                                        ]│  │
│  │  ☐ I confirm the AI findings    ☐ I modify the findings   │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌── FOLLOW-UP RECOMMENDATION ─────────────────────────────┐   │
│  │  Recommended: Re-examine in 1 week (based on ETROP)      │   │
│  │  Next Exam Date: August 6, 2026                          │   │
│  │  Referral: Consider specialist evaluation                │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  [📄 Generate Report]  [💾 Save Session]  [🔄 Re-analyze]      │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 15. Image Viewer — Professional Specification

### 15.1 Core Viewer Features

| Feature | Description | Shortcut |
|---|---|---|
| **Zoom** | Scroll-wheel zoom, fit-to-window, 1:1 pixel, custom levels | `Ctrl+/Ctrl-` |
| **Pan** | Click-drag panning in zoomed view | Middle mouse / Space+drag |
| **Rotate** | 90° increments and free rotation | `R` / `Shift+R` |
| **Brightness** | Real-time brightness adjustment slider | `B` |
| **Contrast** | Real-time contrast adjustment slider | `C` |
| **Histogram** | Live RGB/Grayscale histogram panel | `H` |
| **Channel View** | Isolate Red / Green / Blue channels | `1` / `2` / `3` |
| **AI Overlay** | Toggle Grad-CAM++ heatmap overlay | `A` |
| **Opacity** | Heatmap overlay opacity slider (0–100%) | `O` |
| **Fullscreen** | Immersive fullscreen viewing mode | `F11` |
| **Reset** | Reset all adjustments to defaults | `Home` |

### 15.2 Advanced Viewer Features

| Feature | Description |
|---|---|
| **Measurement Tools** | Ruler tool for measuring distances in pixels (with calibration to mm) |
| **Multi-Image Comparison** | Side-by-side (2×1, 1×2) and quad (2×2) layouts for comparing LE/RE and sessions |
| **Thumbnail Panel** | Bottom strip showing all session images with selection highlight |
| **Metadata Panel** | Collapsible side panel showing image metadata (resolution, capture time, device) |
| **Annotation Drawing** | Freehand lines, circles, rectangles, arrows, text overlays on images |
| **Window/Level** | Medical imaging-style windowing (center/width) for optimal tissue visualization |
| **Invert** | Negative image view (helpful for vessel visualization) |

---

## 16. Database Design

### 16.1 Database Selection

> **Selected: SQLite 3 with SQLCipher encryption (AES-256-CBC)**

**Justification:**
- **Zero-configuration:** No server daemon, no installation, no admin
- **Single-file database:** Easy to backup, transfer, and manage
- **SQLCipher encryption:** Transparent AES-256 encryption at the page level — all data is encrypted at rest
- **Proven reliability:** Used by iOS, Android, Firefox, and thousands of applications worldwide
- **Size capacity:** Up to 140 TB — well beyond any realistic local deployment
- **WAL mode:** Write-Ahead Logging provides crash recovery and concurrent read access

### 16.2 Complete Schema

```sql
-- ================================================================
-- ROP-SIGHT PROFESSIONAL DATABASE SCHEMA v1.0
-- SQLite 3 + SQLCipher (AES-256)
-- ================================================================

-- User Accounts & Authentication
CREATE TABLE Users (
    UserID          TEXT PRIMARY KEY,
    Username        TEXT UNIQUE NOT NULL,
    PasswordHash    TEXT NOT NULL,         -- Argon2id hash
    FullName        TEXT NOT NULL,
    Role            TEXT NOT NULL CHECK (Role IN ('Admin', 'Doctor', 'Technician')),
    LicenseNumber   TEXT,                  -- Medical license (for reports)
    Specialization  TEXT,
    IsActive        BOOLEAN DEFAULT 1,
    CreatedAt       DATETIME DEFAULT (datetime('now')),
    UpdatedAt       DATETIME DEFAULT (datetime('now'))
);

-- Patient Records
CREATE TABLE Patients (
    PatientID           TEXT PRIMARY KEY,
    MRN                 TEXT UNIQUE,        -- Medical Record Number
    FirstName           TEXT NOT NULL,
    LastName             TEXT,
    DateOfBirth         DATE NOT NULL,
    Gender              TEXT CHECK (Gender IN ('Male', 'Female', 'Other')),
    GestationalAgeWeeks INTEGER,            -- GA at birth (weeks)
    GestationalAgeDays  INTEGER,            -- GA at birth (days)
    BirthWeightGrams    REAL,
    MotherName          TEXT,
    FatherName          TEXT,
    ContactNumber       TEXT,
    Address             TEXT,
    BloodGroup          TEXT,
    OxygenTherapy       BOOLEAN,
    Ventilation         BOOLEAN,
    Sepsis              BOOLEAN,
    IVH                 BOOLEAN,            -- Intraventricular Hemorrhage
    RDS                 BOOLEAN,            -- Respiratory Distress Syndrome
    MultipleGestation   BOOLEAN,
    NICUAdmissionDate   DATE,
    Notes               TEXT,
    CreatedAt           DATETIME DEFAULT (datetime('now')),
    UpdatedAt           DATETIME DEFAULT (datetime('now')),
    CreatedBy           TEXT REFERENCES Users(UserID)
);

-- Screening Sessions
CREATE TABLE Sessions (
    SessionID       TEXT PRIMARY KEY,
    PatientID       TEXT NOT NULL REFERENCES Patients(PatientID),
    SessionDate     DATETIME NOT NULL,
    ExaminerID      TEXT REFERENCES Users(UserID),
    PostMenstrualAge TEXT,                 -- PMA at time of exam
    ChronologicalAge INTEGER,             -- Days since birth
    PupilDilation   BOOLEAN DEFAULT 1,
    ExamMethod      TEXT,                 -- 'BIO', 'RetCam', 'Other'
    ClinicalNotes   TEXT,
    OverallDiagnosis TEXT,                -- Clinician's summary
    Status          TEXT DEFAULT 'Pending' CHECK (Status IN ('Pending', 'InProgress', 'Complete', 'Reviewed')),
    CreatedAt       DATETIME DEFAULT (datetime('now')),
    UpdatedAt       DATETIME DEFAULT (datetime('now'))
);

-- Retinal Images
CREATE TABLE Images (
    ImageID         TEXT PRIMARY KEY,
    SessionID       TEXT NOT NULL REFERENCES Sessions(SessionID),
    Eye             TEXT NOT NULL CHECK (Eye IN ('Left', 'Right')),
    FilePath        TEXT NOT NULL,          -- Relative path to encrypted storage
    OriginalFilename TEXT,
    CaptureTimestamp DATETIME,
    CaptureDevice   TEXT,
    Width           INTEGER,
    Height          INTEGER,
    FileSize        INTEGER,               -- bytes
    FileHash        TEXT,                   -- SHA-256 for integrity
    QualityScore    REAL,                   -- 0-100
    QualityStatus   TEXT CHECK (QualityStatus IN ('Pass', 'Warning', 'Fail')),
    SortOrder       INTEGER DEFAULT 0,
    CreatedAt       DATETIME DEFAULT (datetime('now'))
);

-- AI Analysis Results
CREATE TABLE AIResults (
    ResultID        TEXT PRIMARY KEY,
    ImageID         TEXT NOT NULL REFERENCES Images(ImageID),
    ModelName       TEXT NOT NULL,          -- e.g., 'EfficientNet-B0-ROP-v1'
    ModelVersion    TEXT NOT NULL,          -- e.g., '1.0.0'
    
    -- Classification Results
    ROPStage        INTEGER,               -- 0-5
    ROPStageConfidence REAL,               -- 0.0-1.0
    Zone            INTEGER,               -- 1, 2, 3
    ZoneConfidence  REAL,
    PlusDisease     INTEGER,               -- 0=No, 1=Pre-Plus, 2=Plus
    PlusDiseaseConfidence REAL,
    
    -- Derived
    PriorityLevel   TEXT CHECK (PriorityLevel IN ('Normal', 'Watch', 'Urgent', 'Critical')),
    ETROPType       TEXT,                  -- 'Type1', 'Type2', 'None'
    
    -- Heatmap
    HeatmapFilePath TEXT,                  -- Grad-CAM++ output
    
    -- Metadata
    InferenceTimeMs INTEGER,
    PreprocessingTimeMs INTEGER,
    
    -- Doctor Review
    DoctorConfirmed BOOLEAN DEFAULT 0,
    DoctorModifiedStage INTEGER,
    DoctorModifiedZone INTEGER,
    DoctorModifiedPlus INTEGER,
    ReviewedBy      TEXT REFERENCES Users(UserID),
    ReviewedAt      DATETIME,
    
    CreatedAt       DATETIME DEFAULT (datetime('now'))
);

-- Doctor Notes & Annotations
CREATE TABLE Annotations (
    AnnotationID    TEXT PRIMARY KEY,
    ImageID         TEXT REFERENCES Images(ImageID),
    SessionID       TEXT REFERENCES Sessions(SessionID),
    DoctorID        TEXT NOT NULL REFERENCES Users(UserID),
    AnnotationType  TEXT CHECK (AnnotationType IN ('Note', 'Circle', 'Rectangle', 'Arrow', 'Freehand', 'Text')),
    Note            TEXT,
    CoordinatesJSON TEXT,                  -- JSON: {"x":, "y":, "width":, "height":, ...}
    Color           TEXT DEFAULT '#FF0000',
    CreatedAt       DATETIME DEFAULT (datetime('now')),
    UpdatedAt       DATETIME DEFAULT (datetime('now'))
);

-- Follow-up Schedule
CREATE TABLE FollowUps (
    FollowUpID      TEXT PRIMARY KEY,
    SessionID       TEXT NOT NULL REFERENCES Sessions(SessionID),
    PatientID       TEXT NOT NULL REFERENCES Patients(PatientID),
    RecommendedDate DATE NOT NULL,
    Interval        TEXT,                  -- '1 week', '2 weeks', etc.
    Reason          TEXT,
    Status          TEXT DEFAULT 'Scheduled' CHECK (Status IN ('Scheduled', 'Completed', 'Overdue', 'Cancelled')),
    CompletedSessionID TEXT REFERENCES Sessions(SessionID),
    CreatedAt       DATETIME DEFAULT (datetime('now'))
);

-- Generated Reports
CREATE TABLE Reports (
    ReportID        TEXT PRIMARY KEY,
    SessionID       TEXT NOT NULL REFERENCES Sessions(SessionID),
    PatientID       TEXT NOT NULL REFERENCES Patients(PatientID),
    PdfFilePath     TEXT NOT NULL,
    GeneratedAt     DATETIME DEFAULT (datetime('now')),
    GeneratedBy     TEXT REFERENCES Users(UserID),
    ReportHash      TEXT,                  -- SHA-256 for integrity verification
    Signed          BOOLEAN DEFAULT 0,
    SignedBy        TEXT REFERENCES Users(UserID),
    SignedAt        DATETIME,
    SignatureData   TEXT                   -- Digital certificate / hash
);

-- Hospital/Clinic Configuration
CREATE TABLE HospitalConfig (
    ConfigKey       TEXT PRIMARY KEY,
    ConfigValue     TEXT,
    UpdatedAt       DATETIME DEFAULT (datetime('now'))
);
-- Keys: 'hospital_name', 'hospital_address', 'hospital_phone',
--        'hospital_logo_path', 'disclaimer_text', etc.

-- Audit Log (Append-Only)
CREATE TABLE AuditLogs (
    LogID           TEXT PRIMARY KEY,
    Timestamp       DATETIME DEFAULT (datetime('now')),
    UserID          TEXT,
    Username        TEXT,
    Action          TEXT NOT NULL,         -- 'LOGIN', 'LOGOUT', 'VIEW_PATIENT', 'CREATE_SESSION',
                                           -- 'RUN_AI', 'EXPORT_REPORT', 'MODIFY_RECORD', etc.
    EntityType      TEXT,                  -- 'Patient', 'Session', 'Image', 'Report'
    EntityID        TEXT,
    Details         TEXT,                  -- JSON with additional context
    IPAddress       TEXT
);

-- Indexes for Performance
CREATE INDEX idx_patients_mrn ON Patients(MRN);
CREATE INDEX idx_patients_name ON Patients(LastName, FirstName);
CREATE INDEX idx_sessions_patient ON Sessions(PatientID);
CREATE INDEX idx_sessions_date ON Sessions(SessionDate);
CREATE INDEX idx_images_session ON Images(SessionID);
CREATE INDEX idx_airesults_image ON AIResults(ImageID);
CREATE INDEX idx_followups_patient ON FollowUps(PatientID);
CREATE INDEX idx_followups_date ON FollowUps(RecommendedDate);
CREATE INDEX idx_audit_timestamp ON AuditLogs(Timestamp);
CREATE INDEX idx_audit_user ON AuditLogs(UserID);
```

---

## 17. Reporting System Design

### 17.1 PDF Engine Selection

> **Selected: ReportLab (Python)**

**Justification:** ReportLab offers millimeter-perfect placement required for medical compliance documents, extensive image embedding support, and no external dependencies (unlike LaTeX). It is the Python industry standard for enterprise PDF generation.

**Alternative:** WeasyPrint (HTML/CSS → PDF) — suitable if the team has stronger web development skills.

### 17.2 Professional Report Template

```
┌──────────────────────────────────────────────────────────────────┐
│                                                                  │
│  [Hospital Logo]          ROP SCREENING &            Report ID:  │
│                          ANALYSIS REPORT              RPT-00123  │
│  [Hospital Name]                                    Date: Jul 30 │
│  [Hospital Address]                                              │
│  [Phone / Email]                                                 │
│                                                                  │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  SECTION 1: PATIENT DEMOGRAPHICS                                 │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Name: Baby Arjun        │ MRN: MRN-2026-0042           │   │
│  │ DOB: July 15, 2026      │ Gender: Male                  │   │
│  │ GA at Birth: 28 weeks   │ Birth Weight: 1,100 grams     │   │
│  │ Current PMA: 32 weeks   │ Chronological Age: 15 days    │   │
│  │ Mother: Ms. Priya Sharma │ Blood Group: B+              │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  SECTION 2: CLINICAL SUMMARY                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Screening Date: July 30, 2026                            │   │
│  │ Examining Physician: Dr. Rajesh Kumar, MS Ophthalmology  │   │
│  │ Session ID: S-003                                        │   │
│  │ Overall Diagnosis: Stage 2, Zone II, Pre-Plus Disease    │   │
│  │ Priority: 🟡 WATCH — Close Monitoring Required           │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  SECTION 3: IMAGING & AI ANALYSIS                                │
│  ┌────────────────────────────┬────────────────────────────┐   │
│  │    LEFT EYE (OS)           │    RIGHT EYE (OD)          │   │
│  │  ┌──────────────────┐     │  ┌──────────────────┐      │   │
│  │  │                  │     │  │                  │      │   │
│  │  │ [Fundus Image]   │     │  │ [Fundus Image]   │      │   │
│  │  │                  │     │  │                  │      │   │
│  │  └──────────────────┘     │  └──────────────────┘      │   │
│  │  ┌──────────────────┐     │  ┌──────────────────┐      │   │
│  │  │                  │     │  │                  │      │   │
│  │  │ [Heatmap Overlay]│     │  │ [Heatmap Overlay]│      │   │
│  │  │                  │     │  │                  │      │   │
│  │  └──────────────────┘     │  └──────────────────┘      │   │
│  │                           │                            │   │
│  │  ROP Stage: 2   (87%)    │  ROP Stage: 1   (92%)     │   │
│  │  Zone: II       (91%)    │  Zone: II       (95%)     │   │
│  │  Plus Disease: Pre-Plus  │  Plus Disease: No         │   │
│  │  Confidence: 87%         │  Confidence: 92%          │   │
│  └────────────────────────────┴────────────────────────────┘   │
│                                                                  │
│  SECTION 4: DOCTOR'S NOTES                                       │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ "Left eye shows Stage 2 ridge formation in Zone II with  │   │
│  │  early pre-plus vascular changes. Right eye shows        │   │
│  │  demarcation line only. Close monitoring recommended.     │   │
│  │  No treatment indicated at this time."                    │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  SECTION 5: RECOMMENDATIONS                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Follow-up Exam: August 6, 2026 (1 week)                  │   │
│  │ Treatment: Not indicated at this stage                    │   │
│  │ Referral: Consider pediatric retina specialist if         │   │
│  │           progression to Plus disease                     │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ⚠️ DISCLAIMER: AI analysis is an assistive tool and does NOT    │
│  replace professional medical judgment. All findings must be     │
│  verified by a qualified ophthalmologist. Model: EfficientNet-   │
│  B0-ROP v1.0 | Software: ROP-Sight Professional v1.0            │
│                                                                  │
│  ┌────────────────┐                                              │
│  │                │  Examining Physician: ____________________   │
│  │  [QR Code]     │  Name: Dr. Rajesh Kumar                     │
│  │                │  License: MCI-123456                         │
│  │                │  Digital Signature: [Verified ✓]            │
│  └────────────────┘                                              │
│                                                                  │
│  Page 1 of 1                    Generated by ROP-Sight Pro v1.0  │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 17.3 QR Code Content

The QR code encodes a JSON payload containing:
```json
{
  "report_id": "RPT-00123",
  "patient_mrn": "MRN-2026-0042",
  "session_date": "2026-07-30",
  "diagnosis": "Stage 2, Zone II, Pre-Plus",
  "physician": "Dr. Rajesh Kumar",
  "report_hash": "SHA256:a1b2c3d4..."
}
```
This enables **integrity verification** — scanning the QR code and comparing the hash confirms the report has not been tampered with.

---

## 18. Technology Stack Selection

### 18.1 Final Technology Stack

| Component | Selection | Justification |
|---|---|---|
| **Language** | Python 3.10+ | Unified codebase for UI + AI; best ML ecosystem |
| **UI Framework** | PySide6 (Qt 6) | Professional native UI; industry standard for medical/scientific apps |
| **AI Runtime** | ONNX Runtime | Hardware-optimized inference; CPU (AVX2) + GPU (CUDA) support |
| **Training Framework** | PyTorch | Model development and training (development only) |
| **Image Processing** | OpenCV 4.x + scikit-image | Comprehensive image processing; CLAHE, filters, transforms |
| **Database** | SQLite 3 + SQLCipher | Zero-config, encrypted, crash-safe local database |
| **PDF Generation** | ReportLab | Professional-grade PDF with pixel-perfect placement |
| **QR Code** | qrcode (Python) | QR code generation for report verification |
| **Charts/Graphs** | Matplotlib | Confidence charts, histograms in reports |
| **Packaging** | PyInstaller / Nuitka | Standalone .exe distribution (no Python install required) |
| **XAI** | pytorch-grad-cam | Grad-CAM++ and Score-CAM implementation |
| **Testing** | pytest + pytest-qt | Unit testing + Qt UI testing |

### 18.2 Technology Stack Justification

> [!IMPORTANT]
> **Why Python + PySide6 over C# WPF or Electron?**

For an **AI-driven medical imaging** application, the Python ecosystem is the optimal choice:

1. **Single unified codebase:** UI components can directly pass in-memory NumPy arrays to ML models without serialization, IPC bridges, or REST APIs
2. **No architecture split:** C# or Electron would require a separate Python ML backend connected via complex inter-process communication — increasing failure points, latency, and deployment complexity
3. **Qt is medical-grade:** Qt (underlying PySide6) is used by Siemens Healthineers, GE Healthcare, and Philips for medical imaging software
4. **ONNX Runtime native:** Python ONNX Runtime provides the most mature API with hardware-specific kernel selection
5. **Rapid iteration:** Medical AI models evolve quickly; Python allows rapid model integration without recompiling C++ code

### 18.3 Dependency Summary

```
# Core
PySide6>=6.5
onnxruntime>=1.15        # or onnxruntime-gpu for CUDA
opencv-python>=4.8
numpy>=1.24
Pillow>=10.0

# Database
pysqlcipher3>=1.2        # SQLite + SQLCipher bindings

# AI / XAI
pytorch-grad-cam>=1.4    # Grad-CAM++ and Score-CAM
torch>=2.0               # For training and XAI (can be optional in production)
torchvision>=0.15

# Reporting
reportlab>=4.0
qrcode>=7.4
matplotlib>=3.7

# Security
argon2-cffi>=21.3        # Password hashing

# Utilities
cryptography>=41.0       # AES-GCM file encryption
python-dateutil>=2.8
```

---

## 19. Security & Compliance

### 19.1 Data Protection

| Security Layer | Implementation | Standard |
|---|---|---|
| **Database Encryption** | SQLCipher AES-256-CBC | HIPAA §164.312(a)(2)(iv) |
| **Image Encryption** | AES-256-GCM per file | HIPAA Technical Safeguards |
| **Password Storage** | Argon2id hashing | OWASP recommendation |
| **Backup Encryption** | AES-256 encrypted ZIP | HIPAA §164.310(d)(2)(iv) |
| **Data Integrity** | SHA-256 checksums for images and reports | IEC 62304 |
| **Transport (optional)** | TLS 1.3 for cloud sync | HIPAA §164.312(e)(1) |

### 19.2 Access Control

| Feature | Description |
|---|---|
| **Role-Based Access** | Admin (full), Doctor (clinical), Technician (image load only) |
| **Unique User IDs** | Each user has a unique account with individual credentials |
| **Auto-Logoff** | Configurable idle timeout (default: 15 minutes) |
| **Account Lockout** | Lock account after 5 failed login attempts |
| **Session Management** | Single active session per user |

### 19.3 Audit Trail

All actions are logged to an **append-only** audit table:

| Audited Action | Data Captured |
|---|---|
| Login / Logout | Timestamp, UserID, success/failure |
| Patient Record Access | Timestamp, UserID, PatientID, action type |
| AI Analysis Run | Timestamp, UserID, ImageID, model version, results |
| Report Generation | Timestamp, UserID, ReportID |
| Report Export / Print | Timestamp, UserID, ReportID, export format |
| Record Modification | Timestamp, UserID, entity, field, old value, new value |
| Data Export | Timestamp, UserID, export scope, file path |

### 19.4 Medical Device Software Standards

| Standard | Relevance | ROP-Sight Implications |
|---|---|---|
| **IEC 62304** | Medical device software lifecycle | Software classified as **Class B or C** (could contribute to injury if false negative). Requires documented SDLC, unit testing, integration testing, and traceability matrix |
| **ISO 14971** | Risk management for medical devices | Maintain a Risk Management File (RMF) documenting hazards (e.g., "AI false negative"), probability, severity, and mitigations |
| **ISO 13485** | Quality management system | Quality system for design, development, and manufacturing |
| **FDA 21 CFR Part 820** | Quality System Regulation | Design controls, CAPA, production processes |
| **HIPAA** | US patient data privacy | Encryption at rest, access controls, audit trails |
| **GDPR** | EU data protection | Data minimization, right to deletion, consent management |

> [!WARNING]
> **For hackathon/research demonstration:** Compliance is documented as requirements. Full regulatory compliance (FDA 510(k)/De Novo, CE marking) is planned for Version 5 (see Roadmap).

---

## 20. Performance Requirements & Estimates

### 20.1 Target Hardware Specifications

| Component | Minimum | Recommended |
|---|---|---|
| **OS** | Windows 10 64-bit | Windows 11 64-bit |
| **CPU** | Intel i5 / AMD Ryzen 5 | Intel i7 / AMD Ryzen 7 |
| **RAM** | 8 GB | 16 GB |
| **Storage** | 5 GB free (app + model) | 256 GB SSD (app + patient data) |
| **GPU** | Not required (CPU inference) | NVIDIA GTX 1060+ (optional acceleration) |
| **Display** | 1920×1080 | 2560×1440 or higher |

### 20.2 Performance Estimates

| Operation | CPU-Only | With GPU (RTX 3060) |
|---|---|---|
| Application startup | 1.5 – 3 sec | 1.5 – 3 sec |
| AI model loading | 2 – 4 sec | 3 – 6 sec (CUDA init) |
| Image preprocessing | 50 – 150 ms | 50 – 150 ms |
| Single image inference | 300 – 800 ms | 20 – 50 ms |
| Grad-CAM++ generation | 500 – 1500 ms | 50 – 200 ms |
| Quality assessment | 100 – 300 ms | 100 – 300 ms |
| Database query | < 5 ms | < 5 ms |
| Report PDF generation | 0.5 – 1.5 sec | 0.5 – 1.5 sec |
| Full pipeline (1 image) | **~2 – 5 sec** | **~0.5 – 1.5 sec** |

### 20.3 Storage Estimates

| Item | Size |
|---|---|
| Application binary | ~150 MB (PyInstaller bundle) |
| AI model (ONNX) | ~20 MB (EfficientNet-B0) |
| IQA model (ONNX) | ~10 MB (MobileNet-V3) |
| Per retinal image | ~2 – 5 MB |
| Per heatmap | ~0.5 – 1 MB |
| Per session (4–6 images) | ~20 – 30 MB |
| Per patient (3 sessions) | ~60 – 90 MB |
| 1,000 patients | ~60 – 90 GB |
| Database (metadata) | < 50 MB for 10,000 patients |

---

## 21. Risk Analysis

### 21.1 Clinical Risks

| Risk | Probability | Severity | Mitigation |
|---|---|---|---|
| **AI False Negative** (misses treatment-requiring ROP) | Medium | Critical | Clear "assistive tool" disclaimer; require doctor confirmation; display confidence scores prominently; encourage re-analysis of borderline cases |
| **AI False Positive** (unnecessary alarm) | Medium | Moderate | Confidence thresholds; doctor review step before report finalization; "Confirm/Modify" workflow |
| **Poor image quality → unreliable prediction** | High | High | Mandatory automated IQA; reject/warn on poor-quality images before AI analysis |
| **Model bias** (trained on specific camera/population) | Medium | High | Document training data demographics; validate on diverse datasets; recommend retraining on local data |
| **Software crash during critical screening** | Low | Moderate | Auto-save every 30 seconds; WAL database mode; crash recovery on restart |

### 21.2 Technical Risks

| Risk | Probability | Severity | Mitigation |
|---|---|---|---|
| **Database corruption** | Very Low | Critical | SQLite WAL mode; automated daily backups; integrity checks on startup |
| **Model file corruption** | Very Low | High | SHA-256 checksum verification on model load |
| **Insufficient hardware** | Medium | Moderate | Graceful degradation; warn if system doesn't meet minimum specs; CPU-only fallback |
| **PyInstaller packaging issues** | Medium | Moderate | Extensive testing on target OS versions; Nuitka as alternative |

### 21.3 Regulatory Risks

| Risk | Probability | Severity | Mitigation |
|---|---|---|---|
| **Using as autonomous diagnostic without clearance** | Medium | Critical | Clear UI/report disclaimers: "AI-Assisted — Not Autonomous"; require doctor sign-off |
| **HIPAA violation (data breach)** | Low | Critical | Full encryption (SQLCipher + AES-GCM); access controls; audit logging |
| **Inadequate clinical validation** | High (early versions) | High | Document as "Research Use Only" until clinical trials are completed |

---

## 22. Implementation Roadmap

### Version 1.0 — Offline Screening Tool (Hackathon / MVP)

**Timeline:** 3–6 months

| Feature | Status |
|---|---|
| Desktop application shell (PySide6) | 🔲 |
| Patient registration and management | 🔲 |
| Image loading (file browser, drag-drop) | 🔲 |
| Image viewer (zoom, pan, brightness/contrast) | 🔲 |
| Image quality assessment (heuristic) | 🔲 |
| AI screening (EfficientNet-B0, ONNX) | 🔲 |
| Grad-CAM++ heatmap generation | 🔲 |
| Doctor notes and confirmation workflow | 🔲 |
| Follow-up recommendation engine | 🔲 |
| PDF report generation | 🔲 |
| Local SQLite database (SQLCipher) | 🔲 |
| Basic audit logging | 🔲 |
| Dark theme UI | 🔲 |

### Version 2.0 — Cloud Sync & Enhanced Features

**Timeline:** 6–12 months post v1

| Feature | Status |
|---|---|
| Optional cloud backup synchronization | 🔲 |
| Multi-user authentication (enhanced) | 🔲 |
| DICOM image import support | 🔲 |
| Advanced image viewer (measurement, annotation) | 🔲 |
| Batch processing mode | 🔲 |
| Disease progression tracking (longitudinal graphs) | 🔲 |
| CNN-based image quality assessment model | 🔲 |
| Score-CAM for detailed XAI analysis | 🔲 |
| Model update mechanism (download new ONNX weights) | 🔲 |

### Version 3.0 — Telemedicine Integration

**Timeline:** 12–18 months post v1

| Feature | Status |
|---|---|
| Telemedicine referral upload (flagged cases) | 🔲 |
| Remote specialist review workflow | 🔲 |
| Multi-center data aggregation | 🔲 |
| API for integration with hospital EMR/PACS | 🔲 |
| Mobile companion app (view-only) | 🔲 |

### Version 4.0 — Hospital Integration

**Timeline:** 18–24 months post v1

| Feature | Status |
|---|---|
| HL7 FHIR integration | 🔲 |
| DICOM PACS integration | 🔲 |
| Hospital-wide deployment (multi-workstation) | 🔲 |
| Central server with local clients | 🔲 |
| Advanced analytics dashboard | 🔲 |

### Version 5.0 — Regulatory Readiness

**Timeline:** 24–36 months post v1

| Feature | Status |
|---|---|
| FDA 510(k) / De Novo submission preparation | 🔲 |
| CE marking (MDR Class IIa) preparation | 🔲 |
| Clinical trial protocol and execution | 🔲 |
| IEC 62304 full compliance documentation | 🔲 |
| ISO 14971 Risk Management File | 🔲 |
| ISO 13485 Quality Management System | 🔲 |
| Multi-site clinical validation study | 🔲 |

---

## 23. Future Scope

### 23.1 Advanced AI Features

- **Multi-model ensemble:** Combine EfficientNet-B0 + DenseNet-121 for improved accuracy
- **Vessel segmentation:** U-Net based vessel map extraction for quantitative Plus Disease assessment
- **Temporal analysis:** Track disease progression across sessions using LSTM/Transformer on feature sequences
- **Auto-zone detection:** Automated anatomical zone identification from optic disc localization
- **Federated learning:** Multi-hospital model training without sharing patient data

### 23.2 Hardware Integration

- **Direct camera SDK integration:** RetCam, 3nethra neo, Phoenix ICON SDKs for seamless image capture
- **USB camera support:** Direct USB OTG integration with supported ophthalmoscope cameras
- **Barcode/RFID scanner:** Patient ID wristband scanning for rapid patient identification

### 23.3 Research Tools

- **Annotation tool for dataset creation:** Clinicians annotate images to grow local training datasets
- **Model retraining pipeline:** On-premise fine-tuning on hospital-specific image data
- **Research export:** De-identified data export for academic research studies
- **A/B testing framework:** Compare multiple AI model versions on the same dataset

---

## 24. References

### Clinical Guidelines & Landmark Studies

1. **ICROP3:** Chiang MF, Quinn GE, Fielder AR, et al. International Classification of Retinopathy of Prematurity, Third Edition. *Ophthalmology*. 2021;128(10):e51-e68.

2. **ETROP Study:** Good WV, Hardy RJ, Dobson V, et al. The incidence and course of retinopathy of prematurity: findings from the Early Treatment for Retinopathy of Prematurity study. *Arch Ophthalmol*. 2003;121(12):1684-94.

3. **CRYO-ROP Trial:** Palmer EA, Flynn JT, Hardy RJ, et al. Incidence and early course of retinopathy of prematurity. *Ophthalmology*. 1991;98(11):1628-40.

4. **AAP Screening Guidelines:** Fierson WM, American Academy of Pediatrics Section on Ophthalmology. Screening Examination of Premature Infants for Retinopathy of Prematurity. *Pediatrics*. 2018;142(6):e20183061.

5. **ROP Epidemiology:** Blencowe H, Lawn JE, Vazquez T, et al. Preterm-associated visual impairment and estimates of retinopathy of prematurity at regional and global levels for 2010. *Pediatric Research*. 2013;74(S1):35-49.

6. **Third Epidemic:** Gilbert C, Fielder A, Gordillo L, et al. Characteristics of infants with severe retinopathy of prematurity in countries with low, moderate, and high levels of development: implications for screening programs. *Pediatrics*. 2005;115(5):e518-25.

### AI & Machine Learning

7. **i-ROP DL:** Brown JM, Campbell JP, Beers A, et al. Automated diagnosis of plus disease in retinopathy of prematurity using deep convolutional neural networks. *JAMA Ophthalmology*. 2018;136(7):803-810.

8. **EfficientNet:** Tan M, Le QV. EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks. *ICML*. 2019.

9. **Grad-CAM:** Selvaraju RR, Cogswell M, Das A, et al. Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization. *ICCV*. 2017.

10. **Grad-CAM++:** Chattopadhay A, Sarkar A, Howlader P, Balasubramanian VN. Grad-CAM++: Generalized Gradient-Based Visual Explanations for Deep Convolutional Networks. *WACV*. 2018.

11. **Score-CAM:** Wang H, Wang Z, Du M, et al. Score-CAM: Score-Weighted Visual Explanations for Convolutional Neural Networks. *CVPR Workshop*. 2020.

12. **IDx-DR FDA Clearance:** U.S. Food and Drug Administration. FDA permits marketing of artificial intelligence-based device to detect certain diabetes-related eye problems. FDA News Release. April 11, 2018.

### Pathophysiology

13. **ROP Pathophysiology:** Smith LE. Pathogenesis of retinopathy of prematurity. *Growth Horm IGF Res*. 2004;14(Suppl A):S140-4.

14. **ROP Overview:** Chen J, Stahl A, Bhatt A, et al. Retinopathy of Prematurity. In: *StatPearls*. Treasure Island (FL): StatPearls Publishing; 2021.

### Software & Standards

15. **IEC 62304:** International Electrotechnical Commission. Medical device software — Software life cycle processes. IEC 62304:2006+AMD1:2015.

16. **ISO 14971:** International Organization for Standardization. Medical devices — Application of risk management to medical devices. ISO 14971:2019.

17. **Qt in Medical:** The Qt Company. Qt for Medical Applications. qt.io/industries/medical. 2023.

18. **ONNX Runtime:** Microsoft. ONNX Runtime: cross-platform, high performance ML inferencing and training accelerator. onnxruntime.ai. 2023.

### Epidemiological & Organizational Sources

19. **WHO:** World Health Organization. Blindness and vision impairment — Prevention. who.int. 2023.

20. **IAPB:** International Agency for the Prevention of Blindness. ROP — A Global Issue. iapb.org. 2023.

21. **National Eye Institute (NEI/NIH):** Retinopathy of Prematurity. nei.nih.gov. 2023.

22. **American Academy of Ophthalmology (AAO):** Retinopathy of Prematurity Preferred Practice Pattern. aao.org. 2023.

23. **Cleveland Clinic:** Retinopathy of Prematurity (ROP). clevelandclinic.org. 2023.

24. **Johns Hopkins Medicine:** Retinopathy of Prematurity. hopkinsmedicine.org. 2023.

---

> **Document End**
>
> *This document serves as the complete blueprint for ROP-Sight Professional. Every screen, AI component, database table, and feature in the final software must trace back to a requirement in this document.*
>
> *Classification: Confidential — Internal Engineering Document*
>
> *© 2026 ROP-Sight Professional Team. All rights reserved.*
