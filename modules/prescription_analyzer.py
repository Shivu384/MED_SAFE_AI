"""Module 2: Prescription Analyzer — extracts medicines from prescription text."""

import re

from data.drug_database import DRUG_LIST, PRESCRIPTION_DB


def analyze_prescription(text: str) -> list[dict]:
    """
    Parse prescription text and extract recognized medicines with details.

    Returns a list of dicts, each containing:
      - drug, line, dosage, frequency, info (salt, use, desc)
    """
    if not text or not text.strip():
        return []

    lines = re.split(r"[\n;]", text)
    lines = [line.strip() for line in lines if line.strip()]

    extracted = []
    seen = set()

    for line in lines:
        for drug in DRUG_LIST:
            if drug.lower() in line.lower() and drug.lower() not in seen:
                info = PRESCRIPTION_DB.get(drug.lower(), {
                    "salt": drug,
                    "use": "General Medicine",
                    "desc": "Please consult your pharmacist for detailed information.",
                })

                dosage_match = re.search(
                    r"(\d+\s*mg|\d+\s*mcg|\d+\s*ml|\d+\s*iu)", line, re.IGNORECASE
                )
                freq_match = re.search(
                    r"(once daily before food|once daily after food|twice daily after food|twice daily before food|three times daily|once daily|twice daily|once|twice|three times|daily|weekly|after food|before food|at night|morning)",
                    line,
                    re.IGNORECASE,
                )

                extracted.append({
                    "drug": drug,
                    "line": line,
                    "dosage": dosage_match.group(0) if dosage_match else "Not specified",
                    "frequency": freq_match.group(0) if freq_match else "As directed",
                    "info": info,
                })
                seen.add(drug.lower())

    return extracted


def to_structured_json(extracted: list[dict]) -> dict:
    """Convert extracted medicines list into a structured dict for JSON display."""
    result = {}
    for e in extracted:
        result[e["drug"]] = {
            "active_salt": e["info"]["salt"],
            "dosage": e["dosage"],
            "frequency": e["frequency"],
            "primary_use": e["info"]["use"],
        }
    return result
