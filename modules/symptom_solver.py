"""Module 3: Symptom & Doubt Solver — matches symptoms and provides guidance."""

from data.symptom_database import SYMPTOM_DB, DEFAULT_GUIDANCE

SYMPTOM_PRIORITY = [
    "chest pain", "shortness of breath", "chest", "breath",
    "headache", "fever", "nausea", "dizziness",
    "fatigue", "stomach pain", "stomach",
]

ALIAS_MAP = {
    "chest": "chest pain",
    "breath": "shortness of breath",
    "stomach": "stomach pain",
}


def solve_symptoms(text: str) -> dict:
    """
    Analyse symptom text and return structured guidance.

    Returns dict with:
      - matched_symptom: str or None
      - display_name: str
      - is_high_risk: bool
      - factors, remedies, yoga, diet, warnings: lists
    """
    if not text or not text.strip():
        return _default_result("Your Reported Symptoms")

    lower = text.lower()
    matched = None

    for key in SYMPTOM_PRIORITY:
        if key in lower:
            canonical = ALIAS_MAP.get(key, key)
            if canonical in SYMPTOM_DB:
                matched = canonical
                break

    if not matched:
        for key in SYMPTOM_DB:
            if key in lower:
                matched = key
                break

    data = SYMPTOM_DB.get(matched) if matched else None
    display_name = matched.title() if matched else "Your Reported Symptoms"
    is_high_risk = "chest pain" in lower or "breath" in lower

    if data:
        return {
            "matched_symptom": matched,
            "display_name": display_name,
            "is_high_risk": is_high_risk,
            "factors": data["factors"],
            "remedies": data["remedies"],
            "yoga": data["yoga"],
            "diet": data["diet"],
            "warnings": data["warnings"],
        }

    return _default_result(display_name, is_high_risk)


def _default_result(display_name: str, is_high_risk: bool = False) -> dict:
    return {
        "matched_symptom": None,
        "display_name": display_name,
        "is_high_risk": is_high_risk,
        "factors": DEFAULT_GUIDANCE["factors"],
        "remedies": DEFAULT_GUIDANCE["remedies"],
        "yoga": DEFAULT_GUIDANCE["yoga"],
        "diet": DEFAULT_GUIDANCE["diet"],
        "warnings": DEFAULT_GUIDANCE["warnings"],
    }
