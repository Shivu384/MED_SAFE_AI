"""Module 4: Side-Effect Monitor — analyses medication experience reports."""

SYMPTOM_KEYWORDS = {
    "nausea or stomach upset": ["nausea", "nauseous", "vomit", "stomach", "queasy", "sick"],
    "drowsiness or sedation": ["drowsy", "drowsiness", "sleepy", "tired", "fatigue", "sedated", "groggy"],
    "dizziness or lightheadedness": ["dizzy", "lightheaded", "spinning", "faint"],
    "headache": ["headache", "head pain", "migraine"],
    "skin reactions": ["rash", "itch", "hives", "redness", "allergy"],
    "dry mouth": ["dry mouth", "thirst"],
    "constipation": ["constipation", "bloating"],
    "palpitations": ["heart racing", "palpitation", "fast heart", "irregular"],
    "shortness of breath": ["breath", "breathing", "wheezing"],
    "elevated blood pressure": ["blood pressure", "hypertension"],
}

DRUG_SPECIFIC_INFO = {
    "ibuprofen": (
        "Ibuprofen (an NSAID) commonly causes gastrointestinal effects including "
        "nausea, stomach pain, and heartburn, especially when taken without food. "
        "It can also sometimes cause dizziness."
    ),
    "paracetamol": (
        "Paracetamol is generally well tolerated. Rarely, it can cause mild nausea "
        "or allergic reactions. Exceeding the recommended dose is associated with "
        "serious liver effects."
    ),
    "acetaminophen": (
        "Paracetamol/Acetaminophen is generally well tolerated. Rarely, it can cause "
        "mild nausea or allergic reactions. Exceeding the recommended dose is "
        "associated with serious liver effects."
    ),
}


def analyze_side_effects(
    medicine: str,
    experience: str,
    age: int | None = None,
    gender: str = "",
    dosage: str = "",
) -> dict:
    """
    Analyse a user's post-medication experience.

    Returns dict with:
      - medicine, age, gender, dosage
      - detected_symptoms: list[str]
      - specific_info: str or None
      - precaution: str
      - is_severe: bool
    """
    if not medicine or not experience:
        return {"error": "Please provide the medicine name and your experience."}

    lower = experience.lower()
    detected = []
    for symptom_label, keywords in SYMPTOM_KEYWORDS.items():
        if any(k in lower for k in keywords):
            detected.append(symptom_label)

    specific = None
    med_lower = medicine.lower()
    for drug_key, info_text in DRUG_SPECIFIC_INFO.items():
        if drug_key in med_lower:
            specific = info_text
            break

    is_severe = "shortness of breath" in detected or "skin reactions" in detected

    if is_severe:
        precaution = (
            "If you experience difficulty breathing or a skin rash after taking "
            "this medicine, stop the dose and seek immediate medical attention — "
            "these could indicate an allergic reaction."
        )
    elif detected:
        precaution = (
            f"Consider taking {medicine} with food to reduce stomach upset. "
            "If these effects persist for more than 2 days, consult your doctor "
            "or pharmacist."
        )
    else:
        precaution = (
            "Continue monitoring your response to the medication. "
            "Keep your doctor informed at your next visit."
        )

    return {
        "medicine": medicine,
        "age": age,
        "gender": gender,
        "dosage": dosage or "As described",
        "detected_symptoms": detected,
        "specific_info": specific,
        "precaution": precaution,
        "is_severe": is_severe,
    }
