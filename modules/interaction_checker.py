"""Module 1: Medicine Interaction Checker — checks drug-drug interaction pairs."""

from data.drug_database import DRUG_LIST, INTERACTIONS_DB


def fuzzy_match(query: str, drug_list: list[str] = DRUG_LIST) -> str | None:
    """Return the best matching drug name from the list, or None."""
    q = query.lower().strip()
    for d in drug_list:
        if d.lower().startswith(q):
            return d
    for d in drug_list:
        if q in d.lower():
            return d
    return None


def get_suggestions(query: str, exclude: list[str] | None = None) -> list[str]:
    """Return up to 6 drug suggestions matching the query, excluding already-selected."""
    if not query or len(query) < 2:
        return []
    q = query.lower().strip()
    excluded = {e.lower() for e in (exclude or [])}
    return [
        d for d in DRUG_LIST
        if q in d.lower() and d.lower() not in excluded
    ][:6]


def check_interactions(medicines: list[str]) -> dict:
    """
    Check interactions between a list of medicines.

    Returns dict with:
      - "found": list of interaction dicts (pair, severity, desc)
      - "overall_severity": 'high' | 'moderate' | 'low' | 'none'
    """
    if len(medicines) < 2:
        return {"found": [], "overall_severity": "none"}

    found = []
    for i in range(len(medicines)):
        for j in range(i + 1, len(medicines)):
            a = medicines[i].lower()
            b = medicines[j].lower()
            for entry in INTERACTIONS_DB:
                d0 = entry["drugs"][0].lower()
                d1 = entry["drugs"][1].lower()
                if (d0 == a and d1 == b) or (d0 == b and d1 == a):
                    found.append({
                        "pair": [medicines[i], medicines[j]],
                        "severity": entry["severity"],
                        "desc": entry["desc"],
                    })
                    break

    if not found:
        return {"found": [], "overall_severity": "none"}

    if any(f["severity"] == "high" for f in found):
        overall = "high"
    elif any(f["severity"] == "moderate" for f in found):
        overall = "moderate"
    else:
        overall = "low"

    return {"found": found, "overall_severity": overall}
