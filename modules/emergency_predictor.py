"""Module 5: Emergency Risk Predictor — assesses symptom urgency level."""

HIGH_RISK_KEYWORDS = [
    "chest pain", "heart attack", "difficulty breathing", "shortness of breath",
    "unconscious", "fainted", "stroke", "paralysis", "severe bleeding",
    "coughing blood", "vomiting blood", "crushing", "pressure in chest",
    "left arm pain", "jaw pain", "sudden vision", "slurred speech",
    "severe headache", "stiff neck", "high fever", "seizure",
    "convulsion", "overdose",
]

MEDIUM_RISK_KEYWORDS = [
    "moderate pain", "persistent fever", "vomiting", "dizziness",
    "palpitation", "fast heart", "irregular heartbeat", "severe abdominal",
    "appendix", "swelling", "limb pain", "rash", "allergic",
    "difficulty swallowing",
]


def assess_risk(
    symptoms: str,
    age: int | None = None,
    conditions: str = "",
) -> dict:
    """
    Assess emergency risk based on reported symptoms.

    Returns dict with:
      - score: 'LOW' | 'MEDIUM' | 'HIGH'
      - score_num: int (0-100)
      - triggers: list[str]
      - explanation: str
      - next_steps: list[str]
    """
    if not symptoms or not symptoms.strip():
        return {"error": "Please describe your symptoms."}

    lower = symptoms.lower()
    score_num = 20
    triggers = []

    for keyword in HIGH_RISK_KEYWORDS:
        if keyword in lower:
            triggers.append(keyword)
            score_num = max(score_num, 85)

    for keyword in MEDIUM_RISK_KEYWORDS:
        if keyword in lower:
            triggers.append(keyword)
            score_num = max(score_num, 55)

    if age and age > 65:
        score_num = min(score_num + 10, 95)
    if conditions:
        cond_lower = conditions.lower()
        if any(c in cond_lower for c in ["diabetes", "heart", "hypertension"]):
            score_num = min(score_num + 8, 95)

    if score_num >= 75:
        score = "HIGH"
    elif score_num >= 45:
        score = "MEDIUM"
    else:
        score = "LOW"

    # Remove duplicate triggers while preserving order
    seen = set()
    unique_triggers = []
    for t in triggers:
        if t not in seen:
            seen.add(t)
            unique_triggers.append(t)

    explanation = _get_explanation(score)
    next_steps = _get_next_steps(score)

    return {
        "score": score,
        "score_num": score_num,
        "triggers": unique_triggers,
        "explanation": explanation,
        "next_steps": next_steps,
    }


def _get_explanation(score: str) -> str:
    if score == "HIGH":
        return (
            "The symptoms you have described are consistent with potentially "
            "life-threatening conditions that require **immediate emergency care**. "
            "Do not wait to see if symptoms improve."
        )
    if score == "MEDIUM":
        return (
            "Your symptoms suggest a moderate health concern that warrants "
            "**prompt medical evaluation today**. While not immediately "
            "life-threatening, symptoms should be assessed by a healthcare professional."
        )
    return (
        "Based on the information provided, your symptoms appear to be at a "
        "**lower urgency level**. Rest, monitor your condition, and contact "
        "a doctor if symptoms change or worsen."
    )


def _get_next_steps(score: str) -> list[str]:
    if score == "HIGH":
        return [
            "🚨 Call 112 or 911 immediately or go to the nearest Emergency Room",
            "Do not drive yourself — call an ambulance",
            "Stay calm and remain seated or lying down",
            "Loosen tight clothing and keep airways clear",
            "Call someone to stay with you until help arrives",
            "If heart attack is suspected and patient is not allergic: aspirin may be advised by emergency dispatcher",
        ]
    if score == "MEDIUM":
        return [
            "📞 Call your doctor or visit an urgent care clinic today",
            "Avoid strenuous activity or driving if experiencing dizziness",
            "Monitor symptoms every 30 minutes and note any worsening",
            "If symptoms suddenly worsen, escalate to Emergency Room immediately",
            "Ensure someone is with you or reachable",
        ]
    return [
        "🏠 Monitor symptoms at home and rest",
        "Stay hydrated and avoid overexertion",
        "Consult your family doctor within 24–48 hours if not improving",
        "Track symptom severity and duration",
        "Consider teleconsultation if you prefer professional guidance from home",
    ]
