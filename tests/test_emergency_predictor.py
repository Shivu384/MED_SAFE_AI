"""Tests for Module 5: Emergency Risk Predictor."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.emergency_predictor import assess_risk


def test_empty_input():
    result = assess_risk("")
    assert "error" in result


def test_high_risk_chest_pain():
    result = assess_risk("severe chest pain and difficulty breathing")
    assert result["score"] == "HIGH"
    assert result["score_num"] >= 75
    assert len(result["triggers"]) > 0


def test_medium_risk():
    result = assess_risk("persistent fever and vomiting for 2 days")
    assert result["score"] == "MEDIUM"
    assert 45 <= result["score_num"] < 75


def test_low_risk():
    result = assess_risk("mild headache since yesterday")
    assert result["score"] == "LOW"
    assert result["score_num"] < 45


def test_age_factor():
    result_young = assess_risk("moderate pain", age=30)
    result_old = assess_risk("moderate pain", age=70)
    assert result_old["score_num"] >= result_young["score_num"]


def test_conditions_factor():
    result_no_cond = assess_risk("palpitation", conditions="")
    result_with_cond = assess_risk("palpitation", conditions="Diabetes, Hypertension")
    assert result_with_cond["score_num"] >= result_no_cond["score_num"]


def test_next_steps_high():
    result = assess_risk("heart attack symptoms, crushing chest pain")
    assert any("911" in s or "112" in s for s in result["next_steps"])


def test_next_steps_low():
    result = assess_risk("mild tiredness")
    assert any("home" in s.lower() for s in result["next_steps"])


def test_unique_triggers():
    result = assess_risk("chest pain with chest pain repeated")
    triggers = result["triggers"]
    assert len(triggers) == len(set(triggers))


def test_stroke_detection():
    result = assess_risk("slurred speech and sudden vision loss")
    assert result["score"] == "HIGH"
    assert any("slurred speech" in t for t in result["triggers"])
