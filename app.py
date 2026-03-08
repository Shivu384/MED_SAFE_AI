"""
MedSafe AI — Intelligent Healthcare Assistance Platform
Main Streamlit Application

Modules:
  1. Medicine Interaction Checker
  2. Prescription Analyzer
  3. Symptom & Doubt Solver
  4. Side-Effect Monitor
  5. Emergency Risk Predictor
"""

import json
import streamlit as st

from config import (
    APP_ICON,
    APP_SUBTITLE,
    APP_TITLE,
    DISCLAIMER,
    EMERGENCY_NOTICE,
    MODULE_NAMES,
)
from modules.interaction_checker import check_interactions, fuzzy_match, get_suggestions
from modules.prescription_analyzer import analyze_prescription, to_structured_json
from modules.symptom_solver import solve_symptoms
from modules.side_effect_monitor import analyze_side_effects
from modules.emergency_predictor import assess_risk
from utils.visualization import create_risk_gauge, create_severity_chart
from data.drug_database import DRUG_LIST

# ───────────────────────────────────────────
# Page Configuration
# ───────────────────────────────────────────
st.set_page_config(
    page_title=f"{APP_TITLE} — {APP_SUBTITLE}",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ───────────────────────────────────────────
# Custom CSS (dark healthcare theme)
# ───────────────────────────────────────────
st.markdown("""
<style>
    /* Hide Streamlit defaults */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Dark theme overrides */
    .stApp {
        background: linear-gradient(180deg, #050b18 0%, #0a1224 100%);
    }

    /* Card styling */
    .med-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 16px;
    }
    .med-card-safe { border-left: 4px solid #00ff88; }
    .med-card-warning { border-left: 4px solid #ffb800; }
    .med-card-danger { border-left: 4px solid #ff4d6d; }
    .med-card-info { border-left: 4px solid #00d4ff; }
    .med-card-purple { border-left: 4px solid #a78bfa; }

    /* Badge styling */
    .badge {
        display: inline-block;
        padding: 4px 14px;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }
    .badge-safe { background: rgba(0,255,136,0.15); color: #00ff88; }
    .badge-warning { background: rgba(255,184,0,0.15); color: #ffb800; }
    .badge-danger { background: rgba(255,77,109,0.15); color: #ff4d6d; }
    .badge-info { background: rgba(0,212,255,0.15); color: #00d4ff; }
    .badge-purple { background: rgba(167,139,250,0.15); color: #a78bfa; }

    /* Severity tags */
    .sev-high { color: #ff4d6d; font-weight: 700; }
    .sev-moderate { color: #ffb800; font-weight: 700; }
    .sev-low { color: #00d4ff; font-weight: 700; }

    /* Interaction item */
    .interaction-item {
        padding: 14px 18px;
        background: rgba(255,255,255,0.03);
        border-radius: 8px;
        margin-bottom: 10px;
    }
    .interaction-high { border-left: 3px solid #ff4d6d; }
    .interaction-moderate { border-left: 3px solid #ffb800; }
    .interaction-low { border-left: 3px solid #00d4ff; }

    /* Warning boxes */
    .warn-box {
        padding: 12px 16px;
        border-radius: 8px;
        margin: 8px 0;
        font-size: 0.9rem;
        line-height: 1.5;
    }
    .warn-red { background: rgba(255,77,109,0.08); border: 1px solid rgba(255,77,109,0.2); color: #ff8fa3; }
    .warn-yellow { background: rgba(255,184,0,0.07); border: 1px solid rgba(255,184,0,0.2); color: #ffc94d; }
    .warn-blue { background: rgba(0,212,255,0.07); border: 1px solid rgba(0,212,255,0.2); color: #5dd9f6; }
    .warn-green { background: rgba(0,255,136,0.07); border: 1px solid rgba(0,255,136,0.2); color: #00cc6a; }

    /* Drug card */
    .drug-card {
        padding: 16px 20px;
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 14px;
        margin-bottom: 12px;
    }
    .drug-name { font-size: 1.1rem; font-weight: 700; color: #f0f4ff; }
    .drug-salt { font-size: 0.85rem; color: #00d4ff; margin: 4px 0; }
    .drug-use { font-size: 0.85rem; color: #a78bfa; font-weight: 600; }

    /* Hero section */
    .hero-title {
        font-size: 2.8rem;
        font-weight: 800;
        line-height: 1.1;
        letter-spacing: -0.03em;
        color: #f0f4ff;
        margin-bottom: 16px;
    }
    .gradient-text {
        background: linear-gradient(135deg, #00d4ff 0%, #a78bfa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-subtitle {
        font-size: 1.1rem;
        color: #8896b3;
        line-height: 1.7;
        margin-bottom: 24px;
    }

    /* Section headers */
    .section-tag {
        display: inline-block;
        padding: 4px 14px;
        background: rgba(0,212,255,0.1);
        border: 1px solid rgba(0,212,255,0.2);
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 600;
        color: #00d4ff;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 12px;
    }

    /* Stat boxes */
    .stat-box {
        text-align: center;
        padding: 20px;
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 14px;
    }
    .stat-value { font-size: 2rem; font-weight: 700; color: #00d4ff; }
    .stat-label { font-size: 0.8rem; color: #4a5568; text-transform: uppercase; letter-spacing: 0.08em; }

    /* Module pills */
    .module-pill {
        display: inline-block;
        padding: 6px 14px;
        margin: 4px;
        background: rgba(0,212,255,0.08);
        border: 1px solid rgba(0,212,255,0.15);
        border-radius: 50px;
        font-size: 0.85rem;
        color: #00d4ff;
    }

    /* Risk score display */
    .risk-display {
        text-align: center;
        padding: 20px;
    }
    .risk-score-low { font-size: 3rem; font-weight: 800; color: #00ff88; }
    .risk-score-medium { font-size: 3rem; font-weight: 800; color: #ffb800; }
    .risk-score-high { font-size: 3rem; font-weight: 800; color: #ff4d6d; }

    /* JSON display */
    .json-output {
        background: rgba(0,0,0,0.3);
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 8px;
        padding: 16px;
        font-family: 'Courier New', monospace;
        font-size: 0.85rem;
        line-height: 1.7;
        color: #8896b3;
        overflow-x: auto;
        white-space: pre;
    }

    /* Sidebar tweaks */
    section[data-testid="stSidebar"] {
        background: #0a1224;
        border-right: 1px solid rgba(255,255,255,0.09);
    }

    /* Disclaimer bar */
    .disclaimer-bar {
        padding: 12px 20px;
        background: rgba(255,170,0,0.06);
        border: 1px solid rgba(255,170,0,0.15);
        border-radius: 10px;
        font-size: 0.85rem;
        color: #c9933a;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)


# ───────────────────────────────────────────
# Session State Initialization
# ───────────────────────────────────────────
if "medicines" not in st.session_state:
    st.session_state.medicines = []
if "interaction_results" not in st.session_state:
    st.session_state.interaction_results = None
if "prescription_results" not in st.session_state:
    st.session_state.prescription_results = None
if "symptom_results" not in st.session_state:
    st.session_state.symptom_results = None
if "side_effect_results" not in st.session_state:
    st.session_state.side_effect_results = None
if "emergency_results" not in st.session_state:
    st.session_state.emergency_results = None


# ───────────────────────────────────────────
# Sidebar — Navigation & Branding
# ───────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:20px 0;">
        <div style="font-size:2.5rem;">🏥</div>
        <div style="font-size:1.4rem; font-weight:800; color:#f0f4ff; margin-top:8px;">
            MedSafe <span style="color:#00d4ff;">AI</span>
        </div>
        <div style="font-size:0.8rem; color:#4a5568; margin-top:4px;">
            Intelligent Healthcare Assistance
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "Navigate",
        ["🏠 Home", *MODULE_NAMES.values()],
        label_visibility="collapsed",
    )

    st.divider()
    st.markdown(
        '<div class="warn-blue" style="font-size:0.75rem; padding:10px; '
        'background:rgba(0,212,255,0.07); border:1px solid rgba(0,212,255,0.2); '
        'border-radius:8px; color:#5dd9f6;">📋 Educational tool only.<br>'
        'Not medical advice.</div>',
        unsafe_allow_html=True,
    )


# ───────────────────────────────────────────
# HOME PAGE
# ───────────────────────────────────────────
if page == "🏠 Home":
    # Hero
    st.markdown("""
    <div style="padding:40px 0 20px;">
        <span class="section-tag">Educational Platform Only — Not Medical Advice</span>
        <div class="hero-title">
            Your Intelligent<br/>
            <span class="gradient-text">Healthcare</span><br/>
            Assistant
        </div>
        <p class="hero-subtitle">
            MedSafe AI helps you understand medications, symptoms, and health risks
            through structured, AI-powered educational guidance. Always consult a
            licensed medical professional for diagnosis and treatment.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="stat-box"><div class="stat-value">5</div><div class="stat-label">AI Modules</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stat-box"><div class="stat-value">1000+</div><div class="stat-label">Drug Interactions</div></div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="stat-box"><div class="stat-value">24/7</div><div class="stat-label">Availability</div></div>', unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)

    # Disclaimer
    st.markdown(f'<div class="disclaimer-bar">⚠️ <strong>Important:</strong> {DISCLAIMER}</div>', unsafe_allow_html=True)

    # Module overview cards
    st.markdown('<span class="section-tag">AI-Powered Modules</span>', unsafe_allow_html=True)
    st.markdown("## Everything You Need for **Medication Safety**")
    st.caption("Five intelligent modules working together to keep you informed and safe")

    st.markdown("<br/>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="med-card med-card-info">
            <div style="font-size:2rem;">💊</div>
            <h4 style="color:#00d4ff;">Medicine Interaction Checker</h4>
            <p style="color:#8896b3; font-size:0.9rem;">Check for drug–drug interactions and get clear safety notes on your medication combinations.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="med-card med-card-purple">
            <div style="font-size:2rem;">📋</div>
            <h4 style="color:#a78bfa;">Prescription Analyzer</h4>
            <p style="color:#8896b3; font-size:0.9rem;">Extract medicines and active ingredients from prescriptions with simple explanations.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="med-card med-card-safe">
            <div style="font-size:2rem;">🩺</div>
            <h4 style="color:#00ff88;">Symptom & Doubt Solver</h4>
            <p style="color:#8896b3; font-size:0.9rem;">Describe symptoms and receive structured educational guidance, home remedies, and warning signs.</p>
        </div>
        """, unsafe_allow_html=True)

    col4, col5 = st.columns(2)
    with col4:
        st.markdown("""
        <div class="med-card med-card-warning">
            <div style="font-size:2rem;">⚠️</div>
            <h4 style="color:#fb923c;">Side-Effect Monitor</h4>
            <p style="color:#8896b3; font-size:0.9rem;">Log your medication experience and get educational insights on possible contributing factors.</p>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
        <div class="med-card med-card-danger">
            <div style="font-size:2rem;">🚑</div>
            <h4 style="color:#ff4d6d;">Emergency Risk Predictor</h4>
            <p style="color:#8896b3; font-size:0.9rem;">Get a transparent risk assessment with clear next-step guidance when symptoms suggest potential danger.</p>
        </div>
        """, unsafe_allow_html=True)


# ───────────────────────────────────────────
# MODULE 1: Medicine Interaction Checker
# ───────────────────────────────────────────
elif page == MODULE_NAMES["interaction"]:
    st.markdown('<span class="section-tag">Module 1</span>', unsafe_allow_html=True)
    st.markdown("## 💊 Medicine Interaction Checker")
    st.caption("Enter two or more medicines to check for known drug–drug interactions.")
    st.markdown(f'<div class="disclaimer-bar">{DISCLAIMER}</div>', unsafe_allow_html=True)

    # Medicine input
    new_med = st.selectbox(
        "Add a medicine",
        options=[""] + DRUG_LIST,
        index=0,
        key="med_selector",
        help="Select a medicine from the dropdown or type to search.",
    )

    col_add, col_custom = st.columns([1, 2])
    with col_add:
        if st.button("➕ Add Medicine", use_container_width=True):
            if new_med and new_med not in st.session_state.medicines:
                st.session_state.medicines.append(new_med)
                st.rerun()
    with col_custom:
        custom_med = st.text_input("Or type a custom medicine name:", key="custom_med_input")
        if custom_med:
            matched = fuzzy_match(custom_med)
            if matched and matched not in st.session_state.medicines:
                if st.button(f"Add '{matched}'"):
                    st.session_state.medicines.append(matched)
                    st.rerun()
            elif custom_med.strip() and custom_med.strip() not in st.session_state.medicines:
                if st.button(f"Add '{custom_med.strip()}'"):
                    st.session_state.medicines.append(custom_med.strip())
                    st.rerun()

    # Quick-add pills
    st.markdown("**Quick add:** ", unsafe_allow_html=True)
    quick_cols = st.columns(6)
    quick_drugs = ["Aspirin", "Warfarin", "Ibuprofen", "Metformin", "Sertraline", "Diazepam"]
    for i, drug in enumerate(quick_drugs):
        with quick_cols[i]:
            if st.button(drug, key=f"quick_{drug}", use_container_width=True):
                if drug not in st.session_state.medicines:
                    st.session_state.medicines.append(drug)
                    st.rerun()

    # Display selected medicines
    if st.session_state.medicines:
        st.markdown("### Selected Medicines")
        tag_cols = st.columns(min(len(st.session_state.medicines), 6))
        for i, med in enumerate(st.session_state.medicines):
            with tag_cols[i % 6]:
                if st.button(f"✕ {med}", key=f"remove_{i}", use_container_width=True):
                    st.session_state.medicines.pop(i)
                    st.rerun()

    # Check button
    col_check, col_clear = st.columns([3, 1])
    with col_check:
        check_btn = st.button("🔍 Check Interactions", type="primary", use_container_width=True)
    with col_clear:
        if st.button("🗑️ Clear All", use_container_width=True):
            st.session_state.medicines = []
            st.session_state.interaction_results = None
            st.rerun()

    if check_btn:
        if len(st.session_state.medicines) < 2:
            st.warning("⚠️ Please add at least **2 medicines** to check for interactions.")
        else:
            with st.spinner("Analysing drug interactions…"):
                result = check_interactions(st.session_state.medicines)
                st.session_state.interaction_results = result

    # Display results
    if st.session_state.interaction_results:
        result = st.session_state.interaction_results
        st.markdown("---")

        if not result["found"]:
            st.markdown("""
            <div class="med-card med-card-safe">
                <span class="badge badge-safe">✓ Safe</span>
                <h4 style="color:#f0f4ff; margin-top:12px;">No Known Interactions Detected</h4>
                <p style="color:#8896b3;">No clinically documented interactions were found between the medicines you entered. However, always consult your doctor or pharmacist before combining medications.</p>
                <div class="warn-box warn-blue" style="margin-top:12px;">ℹ️ This check covers common known interactions. Always verify with a licensed pharmacist.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            sev = result["overall_severity"]
            card_class = "med-card-danger" if sev == "high" else "med-card-warning" if sev == "moderate" else "med-card-info"
            badge_class = "badge-danger" if sev == "high" else "badge-warning" if sev == "moderate" else "badge-info"
            title = "⚠ Major Interactions Found" if sev == "high" else "⚠ Moderate Interactions Found" if sev == "moderate" else "ℹ Minor Interactions Found"

            st.markdown(f"""
            <div class="med-card {card_class}">
                <span class="badge {badge_class}">{title}</span>
                <h4 style="color:#f0f4ff; margin-top:12px;">Detected Interactions ({len(result['found'])})</h4>
            </div>
            """, unsafe_allow_html=True)

            for interaction in result["found"]:
                sev_class = f"interaction-{interaction['severity']}"
                st.markdown(f"""
                <div class="interaction-item {sev_class}">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                        <strong style="color:#f0f4ff;">💊 {interaction['pair'][0]} ↔ {interaction['pair'][1]}</strong>
                        <span class="sev-{interaction['severity']}">{interaction['severity'].upper()}</span>
                    </div>
                    <p style="color:#8896b3; font-size:0.9rem; margin:0;">{interaction['desc']}</p>
                </div>
                """, unsafe_allow_html=True)

            if sev == "high":
                st.markdown('<div class="warn-box warn-red">🚨 <strong>Consult your doctor immediately</strong> before taking these medicines together. High-severity interactions can be life-threatening.</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="warn-box warn-yellow">⚠️ Please consult your doctor or pharmacist about these interactions before continuing your medication.</div>', unsafe_allow_html=True)

            # Severity chart
            st.plotly_chart(create_severity_chart(result["found"]), use_container_width=True)

            st.markdown('<div class="warn-box warn-blue">📋 This is educational information only. Never stop or change medications without professional guidance.</div>', unsafe_allow_html=True)


# ───────────────────────────────────────────
# MODULE 2: Prescription Analyzer
# ───────────────────────────────────────────
elif page == MODULE_NAMES["prescription"]:
    st.markdown('<span class="section-tag">Module 2</span>', unsafe_allow_html=True)
    st.markdown("## 📋 Prescription Analyzer")
    st.caption("Describe or paste your prescription details to extract and understand each medicine.")
    st.markdown(f'<div class="disclaimer-bar">{DISCLAIMER}</div>', unsafe_allow_html=True)

    prescription_text = st.text_area(
        "Paste prescription text here:",
        height=180,
        placeholder=(
            "Example:\n"
            "1. Tab. Metformin 500mg - twice daily after food\n"
            "2. Cap. Atorvastatin 10mg - once at night\n"
            "3. Tab. Ramipril 5mg - once in the morning"
        ),
        key="prescription_input",
    )

    if st.button("🔍 Analyze Prescription", type="primary", use_container_width=True):
        if not prescription_text.strip():
            st.warning("⚠️ Please enter prescription details.")
        else:
            with st.spinner("Extracting medicines from prescription…"):
                extracted = analyze_prescription(prescription_text)
                st.session_state.prescription_results = extracted

    if st.session_state.prescription_results is not None:
        extracted = st.session_state.prescription_results
        st.markdown("---")

        if not extracted:
            st.markdown("""
            <div class="med-card med-card-warning">
                <span class="badge badge-warning">⚠ Not Detected</span>
                <h4 style="color:#f0f4ff; margin-top:12px;">No Recognized Medicines Found</h4>
                <p style="color:#8896b3;">No medicines from our database were recognized. Please check spelling or enter medicine names line by line.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="med-card med-card-purple">
                <span class="badge badge-purple">✓ Analyzed</span>
                <span style="color:#f0f4ff; font-weight:700; margin-left:12px; font-size:1.1rem;">
                    {len(extracted)} Medicine{"s" if len(extracted) > 1 else ""} Identified
                </span>
            </div>
            """, unsafe_allow_html=True)

            # Medicine detail cards
            st.markdown("### 💊 Medicine Details")
            for med in extracted:
                dosage_badge = f'<span style="font-size:0.8rem; color:#a78bfa; background:rgba(167,139,250,0.1); padding:2px 10px; border-radius:50px;">{med["dosage"]}</span>' if med["dosage"] != "Not specified" else ""
                st.markdown(f"""
                <div class="drug-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span class="drug-name">💊 {med['drug']}</span>
                        {dosage_badge}
                    </div>
                    <div class="drug-salt">Active Ingredient: {med['info']['salt']}</div>
                    <div class="drug-use">{med['info']['use']}</div>
                    <p style="color:#8896b3; font-size:0.9rem; margin-top:6px;">{med['info']['desc']}</p>
                    <p style="color:#4a5568; font-size:0.8rem; margin-top:4px;">Frequency: {med['frequency']}</p>
                </div>
                """, unsafe_allow_html=True)

            # JSON output
            st.markdown("### { } Structured JSON Output")
            json_data = to_structured_json(extracted)
            st.code(json.dumps(json_data, indent=2), language="json")

            st.markdown('<div class="warn-box warn-blue">📋 Always follow your doctor\'s instructions and ask your pharmacist if you have questions about any medicine.</div>', unsafe_allow_html=True)


# ───────────────────────────────────────────
# MODULE 3: Symptom & Doubt Solver
# ───────────────────────────────────────────
elif page == MODULE_NAMES["symptoms"]:
    st.markdown('<span class="section-tag">Module 3</span>', unsafe_allow_html=True)
    st.markdown("## 🩺 Symptom & Doubt Solver")
    st.caption("Describe what you're experiencing to receive structured educational guidance.")
    st.markdown(f'<div class="disclaimer-bar">{DISCLAIMER}</div>', unsafe_allow_html=True)

    # Quick symptom buttons
    st.markdown("**Quick select:**")
    symptom_options = ["Headache", "Fever", "Chest Pain", "Nausea", "Dizziness", "Shortness of Breath", "Fatigue", "Stomach Pain"]
    qs_cols = st.columns(len(symptom_options))

    # Initialize symptom input in session state
    if "symptom_text" not in st.session_state:
        st.session_state.symptom_text = ""

    for i, symptom in enumerate(symptom_options):
        with qs_cols[i]:
            if st.button(symptom, key=f"qs_{symptom}", use_container_width=True):
                current = st.session_state.symptom_text
                addition = symptom.lower()
                st.session_state.symptom_text = f"{current}, {addition}" if current else addition
                st.rerun()

    symptom_input = st.text_area(
        "Describe your symptoms in detail:",
        height=140,
        value=st.session_state.symptom_text,
        placeholder="Example: I have been experiencing severe headache for 2 days, mild fever of 100°F, and muscle aches.",
        key="symptom_input_area",
    )

    if st.button("💬 Get Guidance", type="primary", use_container_width=True):
        text_to_use = symptom_input or st.session_state.symptom_text
        if not text_to_use.strip():
            st.warning("⚠️ Please describe your symptoms.")
        else:
            with st.spinner("Analysing symptoms and preparing guidance…"):
                result = solve_symptoms(text_to_use)
                st.session_state.symptom_results = result
                st.session_state.symptom_text = text_to_use

    if st.session_state.symptom_results:
        result = st.session_state.symptom_results
        st.markdown("---")

        st.markdown(f"""
        <div class="med-card med-card-info">
            <span class="badge badge-info">📋 Guidance</span>
            <span style="color:#f0f4ff; font-weight:700; margin-left:12px; font-size:1.1rem;">
                Educational Guidance: {result['display_name']}
            </span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="warn-box warn-yellow">⚕️ This is general educational information only and is <strong>not a diagnosis</strong>. Please consult a doctor for proper evaluation.</div>', unsafe_allow_html=True)

        if result["is_high_risk"]:
            st.markdown('<div class="warn-box warn-red">🚨 <strong>Symptoms like chest pain or shortness of breath may require immediate medical attention.</strong> Do not delay seeking care.</div>', unsafe_allow_html=True)

        # Factors
        st.markdown("### 🔍 Possible Contributing Factors")
        for factor in result["factors"]:
            st.markdown(f"- {factor}")

        # Remedies
        st.markdown("### 🏠 Home Remedies & Lifestyle Tips")
        for remedy in result["remedies"]:
            st.markdown(f"- {remedy}")

        # Yoga
        st.markdown("### 🧘 Breathing Exercises & Yoga")
        for exercise in result["yoga"]:
            st.markdown(f"- {exercise}")

        # Diet
        st.markdown("### 🥗 Dietary Suggestions")
        for suggestion in result["diet"]:
            st.markdown(f"- {suggestion}")

        # Warnings
        st.markdown("### ⚠️ Warning Signs — Seek Medical Help If You Notice:")
        for warning in result["warnings"]:
            st.markdown(f"- :red[{warning}]")


# ───────────────────────────────────────────
# MODULE 4: Side-Effect Monitor
# ───────────────────────────────────────────
elif page == MODULE_NAMES["side_effects"]:
    st.markdown('<span class="section-tag">Module 4</span>', unsafe_allow_html=True)
    st.markdown("## ⚠️ Side-Effect Monitor")
    st.caption("Log your medication experience to understand possible contributing factors.")
    st.markdown(f'<div class="disclaimer-bar">{DISCLAIMER}</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        se_age = st.number_input("Age", min_value=1, max_value=120, value=None, key="se_age", placeholder="e.g. 45")
    with col2:
        se_gender = st.selectbox("Gender", ["", "Male", "Female", "Other / Prefer not to say"], key="se_gender")

    se_medicine = st.text_input("Medicine Taken", placeholder="e.g. Ibuprofen 400mg", key="se_medicine")
    se_dosage = st.text_input("Dosage & Timing", placeholder="e.g. 400mg, once after lunch", key="se_dosage")

    se_experience = st.text_area(
        "Post-Medication Experience",
        height=140,
        placeholder="Describe what you experienced after taking the medicine...\nExample: About 2 hours after taking the tablet, I felt nauseous and had mild stomach discomfort. Also noticed some drowsiness.",
        key="se_experience",
    )

    if st.button("📊 Analyze My Experience", type="primary", use_container_width=True):
        if not se_medicine or not se_experience:
            st.warning("⚠️ Please fill in at least the medicine name and your experience.")
        else:
            with st.spinner("Analysing your medication experience…"):
                result = analyze_side_effects(
                    medicine=se_medicine,
                    experience=se_experience,
                    age=se_age,
                    gender=se_gender,
                    dosage=se_dosage,
                )
                st.session_state.side_effect_results = result

    if st.session_state.side_effect_results and "error" not in st.session_state.side_effect_results:
        result = st.session_state.side_effect_results
        st.markdown("---")

        st.markdown(f"""
        <div class="med-card med-card-warning">
            <span class="badge badge-warning">📊 Analysis</span>
            <span style="color:#f0f4ff; font-weight:700; margin-left:12px; font-size:1.1rem;">
                Side-Effect Profile: {result['medicine']}
            </span>
        </div>
        """, unsafe_allow_html=True)

        # Logged Profile
        st.markdown("### 👤 Logged Profile")
        profile_parts = []
        if result["age"]:
            profile_parts.append(f"**Age:** {result['age']}")
        if result["gender"]:
            profile_parts.append(f"**Gender:** {result['gender']}")
        profile_parts.append(f"**Dosage:** {result['dosage']}")
        st.markdown(" | ".join(profile_parts))

        # Detected symptoms
        if result["detected_symptoms"]:
            st.markdown("### 🔍 Possible Contributing Factors Detected")
            for symptom in result["detected_symptoms"]:
                st.markdown(f"- {symptom}")

        # Drug-specific info
        if result["specific_info"]:
            st.markdown(f"### 💊 About {result['medicine']}")
            st.info(result["specific_info"])

        # Precaution
        st.markdown("### ⚠️ Key Precaution")
        if result["is_severe"]:
            st.markdown(f'<div class="warn-box warn-red">{result["precaution"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="warn-box warn-yellow">{result["precaution"]}</div>', unsafe_allow_html=True)

        st.markdown('<div class="warn-box warn-blue">📋 This analysis is for educational awareness only. Always report medication experiences to your prescribing doctor.</div>', unsafe_allow_html=True)


# ───────────────────────────────────────────
# MODULE 5: Emergency Risk Predictor
# ───────────────────────────────────────────
elif page == MODULE_NAMES["emergency"]:
    st.markdown('<span class="section-tag">Module 5</span>', unsafe_allow_html=True)
    st.markdown("## 🚑 Emergency Risk Predictor")
    st.caption("Assess the urgency level of your symptoms and get clear next-step guidance.")

    st.markdown(f"""
    <div class="warn-box warn-red" style="margin-bottom:20px;">
        {EMERGENCY_NOTICE}
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f'<div class="disclaimer-bar">{DISCLAIMER}</div>', unsafe_allow_html=True)

    er_symptoms = st.text_area(
        "Describe Your Symptoms",
        height=140,
        placeholder="Describe your current symptoms in detail... Include onset, severity, duration, and any relevant context.",
        key="er_symptoms",
    )

    col1, col2 = st.columns(2)
    with col1:
        er_age = st.number_input("Age", min_value=1, max_value=120, value=None, key="er_age", placeholder="e.g. 58")
    with col2:
        er_conditions = st.text_input("Known Conditions (optional)", placeholder="e.g. Diabetes, Hypertension", key="er_conditions")

    if st.button("🚨 Assess Risk Level", type="primary", use_container_width=True):
        if not er_symptoms or not er_symptoms.strip():
            st.warning("⚠️ Please describe your symptoms.")
        else:
            with st.spinner("Assessing risk level…"):
                result = assess_risk(
                    symptoms=er_symptoms,
                    age=er_age,
                    conditions=er_conditions,
                )
                st.session_state.emergency_results = result

    if st.session_state.emergency_results and "error" not in st.session_state.emergency_results:
        result = st.session_state.emergency_results
        st.markdown("---")

        score = result["score"]
        card_class = "med-card-danger" if score == "HIGH" else "med-card-warning" if score == "MEDIUM" else "med-card-safe"

        st.markdown(f"""
        <div class="med-card {card_class}">
            <span class="badge {'badge-danger' if score == 'HIGH' else 'badge-warning' if score == 'MEDIUM' else 'badge-safe'}">Risk Assessment</span>
            <span style="color:#f0f4ff; font-weight:700; margin-left:12px; font-size:1.1rem;">
                Emergency Risk Predictor Report
            </span>
        </div>
        """, unsafe_allow_html=True)

        # Risk gauge
        st.plotly_chart(
            create_risk_gauge(score, result["score_num"]),
            use_container_width=True,
        )

        # Assessment summary
        st.markdown("### 📋 Assessment Summary")
        st.markdown(result["explanation"])

        if result["triggers"]:
            trigger_text = ", ".join(result["triggers"])
            st.markdown(f"**Key concern indicators:** :red[{trigger_text}]")

        # Next steps
        st.markdown("### ✅ Recommended Next Steps")
        for step in result["next_steps"]:
            st.markdown(f"- {step}")

        st.markdown('<div class="warn-box warn-blue">⚕️ This risk score is for educational awareness only and <strong>is not a medical diagnosis</strong>. When in doubt, always seek professional care.</div>', unsafe_allow_html=True)


# ───────────────────────────────────────────
# Footer
# ───────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; padding:20px 0; color:#4a5568; font-size:0.8rem;">
    <p>⚠️ <strong>Medical Disclaimer:</strong> MedSafe AI is an educational platform only.
    All content is for general informational purposes and does not constitute medical advice,
    diagnosis, or treatment. Always seek the advice of your physician or other qualified
    health provider.</p>
    <p style="margin-top:12px;">© 2026 MedSafe AI — For Educational Purposes Only | Not a substitute for professional medical advice</p>
</div>
""", unsafe_allow_html=True)
