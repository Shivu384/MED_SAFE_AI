# MedSafe AI — Intelligent Healthcare Assistance Platform

> **⚠️ Medical Disclaimer:** MedSafe AI is an educational platform only. All content is for general informational purposes and does not constitute medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional.

## Overview

MedSafe AI is a Streamlit-based healthcare assistance platform with 5 AI-powered modules:

| Module | Description |
|--------|-------------|
| 💊 **Medicine Interaction Checker** | Check drug–drug interactions with severity ratings |
| 📋 **Prescription Analyzer** | Extract medicines from prescription text with details |
| 🩺 **Symptom & Doubt Solver** | Structured educational guidance for reported symptoms |
| ⚠️ **Side-Effect Monitor** | Analyse post-medication experience reports |
| 🚑 **Emergency Risk Predictor** | Assess symptom urgency with risk scoring |

## Project Structure

```
MEDSAFEAI/
├── app.py                      # Main Streamlit application
├── config.py                   # Application configuration
├── requirements.txt            # Python dependencies
├── .streamlit/
│   └── config.toml             # Streamlit theme & server config
├── data/
│   ├── drug_database.py        # Drug list, interactions, prescription DB
│   └── symptom_database.py     # Symptom DB with guidance data
├── modules/
│   ├── interaction_checker.py  # Module 1: Drug interaction logic
│   ├── prescription_analyzer.py# Module 2: Prescription parsing
│   ├── symptom_solver.py       # Module 3: Symptom matching
│   ├── side_effect_monitor.py  # Module 4: Side-effect analysis
│   └── emergency_predictor.py  # Module 5: Emergency risk scoring
├── utils/
│   ├── text_processing.py      # Text sanitization & helpers
│   └── visualization.py        # Plotly chart builders
├── tests/
│   ├── test_interaction_checker.py
│   ├── test_prescription_analyzer.py
│   ├── test_symptom_solver.py
│   ├── test_side_effect_monitor.py
│   └── test_emergency_predictor.py
├── index.html                  # Original HTML frontend (reference)
├── style.css                   # Original CSS (reference)
└── app.js                      # Original JS (reference)
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
streamlit run app.py
```

The app will launch at `http://localhost:8501`.

### 3. Run Tests

```bash
pytest tests/ -v
```

## Milestones

- **Milestone 1** — Environment setup, project structure, Streamlit initialization
- **Milestone 2** — Core logic: interaction checker, prescription analyzer, symptom/side-effect/risk engines
- **Milestone 3** — Streamlit UI: multi-tab layout, session state management, data visualization
- **Milestone 4** — Testing, optimization, deployment preparation

## Technology Stack

- **Python 3.10+**
- **Streamlit** — Web UI framework
- **Plotly** — Interactive charts (risk gauge, severity distribution)
- **Pandas** — Data handling
- **Pillow + pytesseract** — OCR capability (prescription image support)
- **pytest** — Test framework

## License

Educational use only. Not for clinical or diagnostic purposes.
