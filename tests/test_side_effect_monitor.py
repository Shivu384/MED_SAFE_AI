"""Tests for Module 4: Side-Effect Monitor."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.side_effect_monitor import analyze_side_effects


def test_missing_fields():
    result = analyze_side_effects("", "some experience")
    assert "error" in result

    result = analyze_side_effects("Aspirin", "")
    assert "error" in result


def test_nausea_detection():
    result = analyze_side_effects("Ibuprofen", "I felt nauseous after taking it")
    assert "nausea or stomach upset" in result["detected_symptoms"]


def test_drowsiness_detection():
    result = analyze_side_effects("Diazepam", "I felt very drowsy and sleepy")
    assert "drowsiness or sedation" in result["detected_symptoms"]


def test_skin_reaction_severe():
    result = analyze_side_effects("Amoxicillin", "I developed a rash and itching")
    assert result["is_severe"] is True
    assert "skin reactions" in result["detected_symptoms"]


def test_breathing_severe():
    result = analyze_side_effects("Aspirin", "I had difficulty breathing")
    assert result["is_severe"] is True


def test_ibuprofen_specific_info():
    result = analyze_side_effects("Ibuprofen 400mg", "mild stomach pain")
    assert result["specific_info"] is not None
    assert "nsaid" in result["specific_info"].lower()


def test_no_symptoms_detected():
    result = analyze_side_effects("Metformin", "Everything was normal, no issues")
    assert len(result["detected_symptoms"]) == 0
    assert result["is_severe"] is False


def test_profile_fields():
    result = analyze_side_effects("Aspirin", "headache", age=45, gender="Male", dosage="75mg daily")
    assert result["age"] == 45
    assert result["gender"] == "Male"
    assert result["dosage"] == "75mg daily"
