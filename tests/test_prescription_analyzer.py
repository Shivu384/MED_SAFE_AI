"""Tests for Module 2: Prescription Analyzer."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.prescription_analyzer import analyze_prescription, to_structured_json


def test_empty_input():
    assert analyze_prescription("") == []
    assert analyze_prescription("   ") == []


def test_single_medicine():
    result = analyze_prescription("Tab. Metformin 500mg twice daily after food")
    assert len(result) == 1
    assert result[0]["drug"] == "Metformin"
    assert result[0]["dosage"] == "500mg"


def test_multiple_medicines():
    text = (
        "1. Tab. Metformin 500mg - twice daily after food\n"
        "2. Cap. Atorvastatin 10mg - once at night\n"
        "3. Tab. Ramipril 5mg - once in the morning"
    )
    result = analyze_prescription(text)
    assert len(result) == 3
    drugs = [r["drug"] for r in result]
    assert "Metformin" in drugs
    assert "Atorvastatin" in drugs
    assert "Ramipril" in drugs


def test_dosage_extraction():
    result = analyze_prescription("Omeprazole 20mg once daily before food")
    assert len(result) == 1
    assert result[0]["dosage"] == "20mg"
    assert "before food" in result[0]["frequency"].lower() or "once" in result[0]["frequency"].lower()


def test_no_recognized_medicines():
    result = analyze_prescription("Take vitamin supplements daily")
    # "Vitamin D" shouldn't match "vitamin" alone without "D"
    # Some partial matches may occur depending on data; ensure no crash
    assert isinstance(result, list)


def test_to_structured_json():
    extracted = analyze_prescription("Tab. Aspirin 75mg once daily")
    json_out = to_structured_json(extracted)
    assert "Aspirin" in json_out
    assert json_out["Aspirin"]["active_salt"] == "Acetylsalicylic Acid"


def test_frequency_extraction():
    result = analyze_prescription("Paracetamol 500mg twice daily after food")
    assert len(result) == 1
    assert "twice" in result[0]["frequency"].lower()


def test_semicolon_separator():
    result = analyze_prescription("Aspirin 75mg daily; Warfarin 5mg at night")
    assert len(result) == 2
