"""Tests for Module 3: Symptom & Doubt Solver."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.symptom_solver import solve_symptoms


def test_empty_input():
    result = solve_symptoms("")
    assert result["matched_symptom"] is None
    assert result["display_name"] == "Your Reported Symptoms"


def test_headache_match():
    result = solve_symptoms("I have a severe headache for 2 days")
    assert result["matched_symptom"] == "headache"
    assert len(result["factors"]) > 0
    assert len(result["remedies"]) > 0


def test_chest_pain_high_risk():
    result = solve_symptoms("I'm experiencing chest pain and difficulty breathing")
    assert result["is_high_risk"] is True
    assert result["matched_symptom"] == "chest pain"


def test_fever_match():
    result = solve_symptoms("I have fever of 101 degrees for 2 days")
    assert result["matched_symptom"] == "fever"


def test_nausea_match():
    result = solve_symptoms("feeling nausea and vomiting since morning")
    assert result["matched_symptom"] == "nausea"


def test_unknown_symptom_returns_defaults():
    result = solve_symptoms("my elbow is purple")
    assert result["matched_symptom"] is None
    assert len(result["factors"]) > 0
    assert len(result["warnings"]) > 0


def test_shortness_of_breath():
    result = solve_symptoms("having shortness of breath when walking")
    assert result["is_high_risk"] is True
    assert result["matched_symptom"] == "shortness of breath"


def test_stomach_pain():
    result = solve_symptoms("severe stomach pain after eating")
    assert result["matched_symptom"] == "stomach pain"


def test_all_sections_present():
    result = solve_symptoms("headache")
    for key in ["factors", "remedies", "yoga", "diet", "warnings"]:
        assert key in result
        assert isinstance(result[key], list)
        assert len(result[key]) > 0
