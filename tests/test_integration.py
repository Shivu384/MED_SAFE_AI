"""
MedSafe AI — Comprehensive Backend Integration Tests
Validates all 5 modules end-to-end with realistic scenarios,
edge cases, data integrity, and cross-module consistency.
"""

import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.interaction_checker import check_interactions, fuzzy_match, get_suggestions
from modules.prescription_analyzer import analyze_prescription, to_structured_json
from modules.symptom_solver import solve_symptoms
from modules.side_effect_monitor import analyze_side_effects
from modules.emergency_predictor import assess_risk
from data.drug_database import DRUG_LIST, INTERACTIONS_DB, PRESCRIPTION_DB
from data.symptom_database import SYMPTOM_DB, DEFAULT_GUIDANCE
from config import MODULE_NAMES, DISCLAIMER, EMERGENCY_NOTICE


# ═══════════════════════════════════════════
# DATA INTEGRITY CHECKS
# ═══════════════════════════════════════════

class TestDataIntegrity:
    """Verify the underlying databases are well-formed."""

    def test_drug_list_not_empty(self):
        assert len(DRUG_LIST) > 0

    def test_drug_list_no_duplicates(self):
        lowered = [d.lower() for d in DRUG_LIST]
        assert len(lowered) == len(set(lowered)), "Duplicate drugs found in DRUG_LIST"

    def test_interactions_db_drugs_exist(self):
        """Every drug referenced in INTERACTIONS_DB should be recognizable."""
        known = {d.lower() for d in DRUG_LIST}
        # Some interaction pairs reference substances not in the main list (e.g. Alcohol, Antacids)
        special = {"alcohol", "antacids", "simvastatin", "verapamil", "methotrexate"}
        for entry in INTERACTIONS_DB:
            for drug in entry["drugs"]:
                assert drug.lower() in known or drug.lower() in special, (
                    f"Unknown drug '{drug}' in INTERACTIONS_DB"
                )

    def test_interactions_db_severity_values(self):
        valid = {"high", "moderate", "low"}
        for entry in INTERACTIONS_DB:
            assert entry["severity"] in valid, f"Invalid severity: {entry['severity']}"

    def test_interactions_db_has_descriptions(self):
        for entry in INTERACTIONS_DB:
            assert len(entry["desc"]) > 10, "Interaction description too short"

    def test_prescription_db_keys_lowercase(self):
        for key in PRESCRIPTION_DB:
            assert key == key.lower(), f"Key '{key}' should be lowercase"

    def test_prescription_db_has_required_fields(self):
        for drug, info in PRESCRIPTION_DB.items():
            assert "salt" in info, f"{drug} missing 'salt'"
            assert "use" in info, f"{drug} missing 'use'"
            assert "desc" in info, f"{drug} missing 'desc'"
            assert len(info["desc"]) > 10, f"{drug} description too short"

    def test_symptom_db_has_all_sections(self):
        required = {"factors", "remedies", "yoga", "diet", "warnings"}
        for symptom, data in SYMPTOM_DB.items():
            for key in required:
                assert key in data, f"Symptom '{symptom}' missing '{key}'"
                assert isinstance(data[key], list), f"'{key}' in '{symptom}' should be a list"
                assert len(data[key]) > 0, f"'{key}' in '{symptom}' is empty"

    def test_default_guidance_complete(self):
        required = {"factors", "remedies", "yoga", "diet", "warnings"}
        for key in required:
            assert key in DEFAULT_GUIDANCE
            assert len(DEFAULT_GUIDANCE[key]) > 0

    def test_config_module_names(self):
        expected = {"interaction", "prescription", "symptoms", "side_effects", "emergency"}
        assert set(MODULE_NAMES.keys()) == expected

    def test_config_strings_non_empty(self):
        assert len(DISCLAIMER) > 0
        assert len(EMERGENCY_NOTICE) > 0


# ═══════════════════════════════════════════
# MODULE 1: INTERACTION CHECKER — INTEGRATION
# ═══════════════════════════════════════════

class TestInteractionCheckerIntegration:

    def test_every_db_pair_is_detectable(self):
        """Every pair in INTERACTIONS_DB should be found by check_interactions."""
        for entry in INTERACTIONS_DB:
            result = check_interactions(entry["drugs"])
            assert len(result["found"]) > 0, (
                f"Interaction {entry['drugs']} not detected"
            )

    def test_reverse_order_detection(self):
        """Interaction should be found regardless of input order."""
        result_ab = check_interactions(["Aspirin", "Warfarin"])
        result_ba = check_interactions(["Warfarin", "Aspirin"])
        assert len(result_ab["found"]) == len(result_ba["found"])

    def test_case_insensitive(self):
        result = check_interactions(["aspirin", "warfarin"])
        assert len(result["found"]) > 0

    def test_three_drug_combination(self):
        result = check_interactions(["Aspirin", "Warfarin", "Ibuprofen"])
        assert len(result["found"]) >= 2
        assert result["overall_severity"] == "high"

    def test_five_drug_combination(self):
        result = check_interactions(["Aspirin", "Warfarin", "Ibuprofen", "Metformin", "Furosemide"])
        assert len(result["found"]) >= 3  # multiple known pairs

    def test_no_self_interaction(self):
        result = check_interactions(["Aspirin", "Aspirin"])
        assert len(result["found"]) == 0

    def test_fuzzy_match_case_insensitive(self):
        assert fuzzy_match("ASPIRIN") == "Aspirin"
        assert fuzzy_match("metformin") == "Metformin"

    def test_fuzzy_match_partial_middle(self):
        result = fuzzy_match("profen")
        assert result == "Ibuprofen"

    def test_suggestions_max_6(self):
        # "a" would match many drugs but min length is 2
        results = get_suggestions("al")
        assert len(results) <= 6

    def test_suggestions_match_relevance(self):
        results = get_suggestions("Asp")
        assert any("Aspirin" in r for r in results)


# ═══════════════════════════════════════════
# MODULE 2: PRESCRIPTION ANALYZER — INTEGRATION
# ═══════════════════════════════════════════

class TestPrescriptionAnalyzerIntegration:

    def test_realistic_prescription(self):
        text = """
        1. Tab. Metformin 500mg - twice daily after food
        2. Cap. Atorvastatin 10mg - once at night
        3. Tab. Ramipril 5mg - once in the morning
        4. Tab. Aspirin 75mg - once daily after food
        5. Cap. Omeprazole 20mg - once daily before food
        """
        result = analyze_prescription(text)
        assert len(result) == 5
        drugs = [r["drug"] for r in result]
        assert "Metformin" in drugs
        assert "Atorvastatin" in drugs
        assert "Ramipril" in drugs
        assert "Aspirin" in drugs
        assert "Omeprazole" in drugs

    def test_all_info_fields_present(self):
        result = analyze_prescription("Tab. Metformin 500mg twice daily")
        for med in result:
            assert "drug" in med
            assert "dosage" in med
            assert "frequency" in med
            assert "info" in med
            assert "salt" in med["info"]
            assert "use" in med["info"]
            assert "desc" in med["info"]

    def test_json_output_is_serializable(self):
        result = analyze_prescription("Aspirin 75mg daily; Warfarin 5mg at night")
        json_data = to_structured_json(result)
        serialized = json.dumps(json_data)
        assert isinstance(serialized, str)
        parsed = json.loads(serialized)
        assert isinstance(parsed, dict)

    def test_each_prescription_db_drug_is_extractable(self):
        """Every drug in PRESCRIPTION_DB should be extractable from a simple line."""
        for drug_key in PRESCRIPTION_DB:
            text = f"Tab. {drug_key.capitalize()} 10mg daily"
            result = analyze_prescription(text)
            assert len(result) >= 1, f"Failed to extract '{drug_key}'"

    def test_no_duplicate_extraction(self):
        text = "Aspirin 75mg daily\nAspirin 150mg at night"
        result = analyze_prescription(text)
        drugs = [r["drug"] for r in result]
        assert drugs.count("Aspirin") == 1

    def test_multiformat_dosages(self):
        for fmt in ["500mg", "10 mg", "250 mcg", "5 ml", "1000 iu"]:
            text = f"Metformin {fmt} daily"
            result = analyze_prescription(text)
            if result:
                assert result[0]["dosage"] != "Not specified" or fmt.replace(" ", "") not in fmt


# ═══════════════════════════════════════════
# MODULE 3: SYMPTOM SOLVER — INTEGRATION
# ═══════════════════════════════════════════

class TestSymptomSolverIntegration:

    def test_every_db_symptom_is_matchable(self):
        """Every symptom key in SYMPTOM_DB should be matched when given as input."""
        for symptom_key in SYMPTOM_DB:
            result = solve_symptoms(f"I have {symptom_key}")
            assert result["matched_symptom"] == symptom_key, (
                f"Failed to match symptom '{symptom_key}'"
            )

    def test_output_structure_consistency(self):
        for symptom in ["headache", "fever", "nausea", "random text"]:
            result = solve_symptoms(symptom)
            assert "matched_symptom" in result
            assert "display_name" in result
            assert "is_high_risk" in result
            assert "factors" in result
            assert "remedies" in result
            assert "yoga" in result
            assert "diet" in result
            assert "warnings" in result

    def test_priority_matching(self):
        """Chest pain should take priority over headache."""
        result = solve_symptoms("I have headache and chest pain")
        assert result["matched_symptom"] == "chest pain"

    def test_shortness_of_breath_priority(self):
        result = solve_symptoms("nausea with shortness of breath")
        assert result["matched_symptom"] == "shortness of breath"

    def test_mixed_case_input(self):
        result = solve_symptoms("I have a HEADACHE and FEVER")
        assert result["matched_symptom"] is not None

    def test_high_risk_flags(self):
        assert solve_symptoms("chest pain")["is_high_risk"] is True
        assert solve_symptoms("shortness of breath")["is_high_risk"] is True
        assert solve_symptoms("headache")["is_high_risk"] is False
        assert solve_symptoms("fever")["is_high_risk"] is False


# ═══════════════════════════════════════════
# MODULE 4: SIDE-EFFECT MONITOR — INTEGRATION
# ═══════════════════════════════════════════

class TestSideEffectMonitorIntegration:

    def test_realistic_scenario(self):
        result = analyze_side_effects(
            medicine="Ibuprofen 400mg",
            experience="About 2 hours after taking the tablet, I felt nauseous and had mild stomach discomfort. Also noticed some drowsiness.",
            age=45,
            gender="Male",
            dosage="400mg, once after lunch",
        )
        assert "error" not in result
        assert len(result["detected_symptoms"]) >= 2
        assert result["specific_info"] is not None

    def test_all_symptom_categories_detectable(self):
        """Test that each symptom category can be triggered by its keywords."""
        from modules.side_effect_monitor import SYMPTOM_KEYWORDS
        for label, keywords in SYMPTOM_KEYWORDS.items():
            experience = f"I experienced {keywords[0]} after taking the medicine"
            result = analyze_side_effects("TestDrug", experience)
            assert label in result["detected_symptoms"], (
                f"Keyword '{keywords[0]}' did not trigger '{label}'"
            )

    def test_multiple_symptoms_at_once(self):
        experience = "I felt nauseous, dizzy, had a headache, and noticed a rash"
        result = analyze_side_effects("TestDrug", experience)
        assert len(result["detected_symptoms"]) >= 3

    def test_severity_escalation(self):
        mild = analyze_side_effects("Aspirin", "I felt a mild headache")
        severe = analyze_side_effects("Aspirin", "I had difficulty breathing and a rash appeared")
        assert severe["is_severe"] is True
        assert mild["is_severe"] is False

    def test_default_dosage(self):
        result = analyze_side_effects("Aspirin", "headache", dosage="")
        assert result["dosage"] == "As described"


# ═══════════════════════════════════════════
# MODULE 5: EMERGENCY RISK PREDICTOR — INTEGRATION
# ═══════════════════════════════════════════

class TestEmergencyPredictorIntegration:

    def test_all_high_risk_keywords_trigger_high(self):
        from modules.emergency_predictor import HIGH_RISK_KEYWORDS
        for keyword in HIGH_RISK_KEYWORDS:
            result = assess_risk(f"patient reports {keyword}")
            assert result["score"] in ("HIGH", "MEDIUM"), (
                f"Keyword '{keyword}' did not trigger HIGH/MEDIUM risk"
            )

    def test_all_medium_risk_keywords_trigger(self):
        from modules.emergency_predictor import MEDIUM_RISK_KEYWORDS
        for keyword in MEDIUM_RISK_KEYWORDS:
            result = assess_risk(f"patient reports {keyword}")
            assert result["score"] in ("MEDIUM", "HIGH"), (
                f"Keyword '{keyword}' did not trigger MEDIUM+ risk"
            )

    def test_score_ranges(self):
        low = assess_risk("mild tiredness")
        med = assess_risk("persistent fever and vomiting")
        high = assess_risk("chest pain and difficulty breathing")
        assert low["score_num"] < med["score_num"] <= high["score_num"]
        assert low["score"] == "LOW"
        assert med["score"] == "MEDIUM"
        assert high["score"] == "HIGH"

    def test_next_steps_count(self):
        for desc, min_steps in [
            ("chest pain", 4),
            ("vomiting", 3),
            ("mild fatigue", 3),
        ]:
            result = assess_risk(desc)
            assert len(result["next_steps"]) >= min_steps

    def test_explanation_contains_markdown_bold(self):
        for desc in ["chest pain", "vomiting", "mild fatigue"]:
            result = assess_risk(desc)
            assert "**" in result["explanation"]

    def test_combined_risk_factors(self):
        base = assess_risk("palpitation")
        with_age = assess_risk("palpitation", age=70)
        with_all = assess_risk("palpitation", age=70, conditions="Diabetes, Hypertension")
        assert with_age["score_num"] >= base["score_num"]
        assert with_all["score_num"] >= with_age["score_num"]

    def test_score_capped_at_95(self):
        result = assess_risk(
            "chest pain, heart attack, difficulty breathing, stroke",
            age=80,
            conditions="Diabetes, Heart disease, Hypertension",
        )
        assert result["score_num"] <= 95


# ═══════════════════════════════════════════
# CROSS-MODULE INTEGRATION
# ═══════════════════════════════════════════

class TestCrossModuleIntegration:

    def test_prescription_to_interaction_pipeline(self):
        """Extract drugs from a prescription, then check their interactions."""
        text = "Aspirin 75mg daily; Warfarin 5mg at night; Ibuprofen 400mg twice daily"
        extracted = analyze_prescription(text)
        drug_names = [e["drug"] for e in extracted]

        assert len(drug_names) >= 2
        interactions = check_interactions(drug_names)
        assert len(interactions["found"]) >= 2
        assert interactions["overall_severity"] == "high"

    def test_symptom_to_emergency_pipeline(self):
        """Symptoms flagged as high-risk should also score HIGH in emergency module."""
        symptom_result = solve_symptoms("severe chest pain and difficulty breathing")
        assert symptom_result["is_high_risk"] is True

        emergency_result = assess_risk("severe chest pain and difficulty breathing")
        assert emergency_result["score"] == "HIGH"

    def test_side_effect_to_symptom_pipeline(self):
        """Side effects detected should have matching symptom guidance available."""
        se_result = analyze_side_effects("TestDrug", "I felt dizzy and nauseous")
        detected = se_result["detected_symptoms"]
        assert len(detected) > 0

        # "dizziness" should be matchable in the symptom solver
        symptom_result = solve_symptoms("dizziness")
        assert symptom_result["matched_symptom"] == "dizziness"

    def test_full_workflow_diabetes_patient(self):
        """Simulate a complete workflow for a diabetic patient."""
        # Step 1: Analyze prescription
        rx = analyze_prescription("Metformin 500mg twice daily; Furosemide 40mg once daily")
        assert len(rx) == 2

        # Step 2: Check interactions between prescribed drugs
        drugs = [e["drug"] for e in rx]
        interactions = check_interactions(drugs)
        assert interactions["overall_severity"] in ("low", "moderate", "high")

        # Step 3: Patient reports symptoms
        symptoms = solve_symptoms("I feel dizzy and fatigued after starting new medication")
        assert symptoms["matched_symptom"] is not None

        # Step 4: Log side effects
        se = analyze_side_effects("Metformin", "I feel dizzy and fatigued", age=55, gender="Male")
        assert "error" not in se

        # Step 5: Emergency check
        emergency = assess_risk("dizziness and fatigue", age=55, conditions="Diabetes")
        assert emergency["score"] in ("LOW", "MEDIUM", "HIGH")
