# Existing ROP Software Study

Reference analysis of commercial and open-source tools to inform ROP-SIGHT UI/UX design.

**Goal:** Understand patient registration, image viewing, reporting, navigation, and clinical workflow patterns before designing our interface.

Store screenshots in: `Research/Software-Screenshots/{tool-name}/`

---

## Tools to Study

| Tool | Type | Access | Priority |
|---|---|---|---|
| RetCam Envision (Natus) | ROP imaging system | Product videos, brochures, demos | ⭐⭐⭐ High |
| Phoenix ICON | ROP imaging system | Product website, YouTube demos | ⭐⭐⭐ High |
| Forus 3nethra neo | Portable ROP camera | forushealth.com, demo videos | ⭐⭐⭐ High |
| RadiAnt DICOM Viewer | Windows DICOM viewer | Free trial: radiantviewer.com | ⭐⭐ Medium |
| Weasis | Open-source DICOM viewer | weasis.org — free download | ⭐⭐ Medium |
| Horos | macOS DICOM viewer | horosproject.org | ⭐ Low (macOS) |

---

## RetCam (Natus / Clarity Medical)

**Website:** https://www.natus.com/products/retcam-envision-imaging-system/

### What to study

| Area | Observed patterns | Apply to ROP-SIGHT |
|---|---|---|
| **Patient registration** | MRN, DOB, GA, BW fields; NICU integration | Mirror demographic fields in patient dialog |
| **Image capture workflow** | Eye selection (OD/OS), series per session | Left/Right eye tabs in workspace |
| **Image viewer** | Zoom, pan, brightness; thumbnail strip at bottom | Core viewer features in PRD §15 |
| **Reporting** | Structured ROP report with stage/zone/plus fields | PDF template in PRD §17 |
| **Telemedicine** | Cloud upload for remote expert review | v3 feature; note workflow for future |
| **Navigation** | Patient list → session → image → report | Match dashboard → workspace → results flow |

### Screenshots to capture

- [ ] Patient registration form
- [ ] Live capture / image review screen
- [ ] Report template output
- [ ] Patient history / longitudinal view

**Search terms:** "RetCam Envision demo", "RetCam ROP screening workflow"

---

## Phoenix ICON (Phoenix Technology Group)

**Website:** https://phoenixtech.com/

### What to study

| Area | Observed patterns | Apply to ROP-SIGHT |
|---|---|---|
| **Role-based access** | Admin, technician, physician roles | FR-001 in PRD |
| **Real-time controls** | Gain, light intensity sliders during capture | Brightness/contrast in viewer (post-capture) |
| **Infection control UI** | Handpiece soak timer display | Not needed for software-only tool |
| **DICOM integration** | PACS export, structured reports | v2 DICOM import |
| **Enterprise security** | Login, audit trail | Security requirements in PRD §19 |

### Screenshots to capture

- [ ] Login / role selection
- [ ] Imaging interface with controls
- [ ] Report generation screen

---

## Forus 3nethra neo (Forus Health)

**Website:** https://www.forushealth.com/3nethra-neo/

### What to study

| Area | Observed patterns | Apply to ROP-SIGHT |
|---|---|---|
| **Portability focus** | Minimal UI, large touch targets | Design for laptop touchscreens in NICU |
| **NeoCare telemedicine** | Cloud-based image sharing | Optional v2 sync |
| **Image quality feedback** | Capture-time quality indicators | Our IQA gate (FR-005) |
| **Lightweight workflow** | Few steps from capture to report | ≤7 clicks goal in PRD §14.1 |

### Screenshots to capture

- [ ] Handpiece / capture UI
- [ ] Telemedicine review interface
- [ ] Mobile/tablet layout (if available)

---

## RadiAnt DICOM Viewer (Windows)

**Download:** https://www.radiantviewer.com/ (free trial)

### What to study

| Feature | Why it matters |
|---|---|
| Fast image loading | Performance benchmark for our viewer |
| Window/Level (right-drag) | Medical imaging standard — implement in viewer |
| MPR / side-by-side layout | Comparison mode for OD vs OS |
| Minimal chrome, dark UI | Default dark theme justification |
| Keyboard shortcuts | Every tool needs a shortcut (PRD §15) |
| Thumbnail series panel | Bottom strip navigation |

### Install and capture

- [ ] Install RadiAnt trial on Windows
- [ ] Load sample DICOM or PNG medical images
- [ ] Screenshot: main viewer with tools
- [ ] Screenshot: window/level adjustment
- [ ] Screenshot: comparison layout

---

## Weasis (Open Source DICOM Viewer)

**Download:** https://weasis.org/en/index.html (free, no trial limit)

### What to study

| Feature | Why it matters |
|---|---|
| Open-source UI patterns | Free reference implementation |
| DICOM metadata panel | Collapsible side panel design |
| Multi-monitor support | Extended desktop for comparison |
| Plugin architecture | Future extensibility pattern |

### Install and capture

- [ ] Install Weasis
- [ ] Screenshot: study browser
- [ ] Screenshot: image viewer with metadata
- [ ] Screenshot: annotation tools (if available)

---

## Common UI Patterns (Cross-Tool Summary)

Extract these patterns into Figma design system:

| Pattern | Implementation in ROP-SIGHT |
|---|---|
| **Dark theme default** | QSS dark stylesheet; `#1e1e2e` background |
| **High-contrast priority badges** | Red/Orange/Yellow/Green for Critical/Urgent/Watch/Normal |
| **Thumbnail strip** | Bottom panel in image viewer |
| **Left sidebar navigation** | Dashboard, Patients, Settings |
| **Toolbar (always visible)** | Zoom, Pan, W/L, Heatmap toggle |
| **Patient banner (top)** | Name, MRN, GA, BW, priority badge — always visible in workspace |
| **Structured report fields** | Stage, Zone, Plus as dropdowns + AI suggestion pre-fill |
| **Confirmation workflow** | "Confirm AI" / "Modify findings" checkboxes before report |
| **Keyboard shortcuts** | Document in Settings → Shortcuts tab |

---

## Workflow Comparison Matrix

| Step | RetCam | Phoenix ICON | 3nethra neo | **ROP-SIGHT** |
|---|---|---|---|---|
| Patient entry | ✅ | ✅ | ✅ | ✅ |
| Image capture | ✅ Hardware | ✅ Hardware | ✅ Hardware | ❌ Import only (v1) |
| Quality check | Manual | Manual | Partial auto | ✅ **AI IQA** |
| AI analysis | ❌ | ❌ | ❌ | ✅ **Local AI** |
| Heatmap / XAI | ❌ | ❌ | ❌ | ✅ **Grad-CAM++** |
| Structured report | Basic | Basic | Basic | ✅ **PDF + QR** |
| Follow-up scheduling | Manual | Manual | Manual | ✅ **Auto ETROP rules** |
| Offline operation | Partial | Partial | Partial | ✅ **Full offline** |

---

## Screenshot Collection Checklist

```text
Research/Software-Screenshots/
├── retcam/
│   ├── 01_patient_registration.png
│   ├── 02_image_capture.png
│   ├── 03_image_review.png
│   └── 04_report_output.png
├── phoenix-icon/
│   ├── 01_login.png
│   └── 02_imaging_interface.png
├── 3nethra-neo/
│   └── 01_workflow.png
├── radiant/
│   ├── 01_main_viewer.png
│   ├── 02_window_level.png
│   └── 03_comparison.png
└── weasis/
    ├── 01_study_browser.png
    └── 02_viewer_metadata.png
```

---

## Action Items

1. Watch RetCam and Phoenix ICON product videos on YouTube (search: "RetCam Envision training", "Phoenix ICON ROP")
2. Install RadiAnt trial + Weasis on development machine
3. Capture minimum 15 screenshots total
4. Fill in `Research/Competitive-Analysis/FEATURE_MATRIX.md` with findings
5. Share screenshot folder with UI designer for Figma reference

**Estimated time:** 4–6 hours
