"""Tests for Module 1: Medicine Interaction Checker."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.interaction_checker import check_interactions, fuzzy_match, get_suggestions


def test_fuzzy_match_exact():
    assert fuzzy_match("Aspirin") == "Aspirin"


def test_fuzzy_match_partial():
    assert fuzzy_match("asp") == "Aspirin"


def test_fuzzy_match_no_match():
    assert fuzzy_match("xyznonexistent") is None


def test_get_suggestions_returns_results():
    results = get_suggestions("met")
    assert len(results) > 0
    assert all("met" in r.lower() for r in results)


def test_get_suggestions_excludes_selected():
    results = get_suggestions("met", exclude=["Metformin"])
    assert "Metformin" not in results


def test_get_suggestions_short_query():
    assert get_suggestions("m") == []


def test_check_interactions_single_medicine():
    result = check_interactions(["Aspirin"])
    assert result["found"] == []
    assert result["overall_severity"] == "none"


def test_check_interactions_known_high():
    result = check_interactions(["Aspirin", "Warfarin"])
    assert len(result["found"]) > 0
    assert result["overall_severity"] == "high"


def test_check_interactions_known_moderate():
    result = check_interactions(["Levothyroxine", "Calcium"])
    assert len(result["found"]) > 0
    assert result["overall_severity"] == "moderate"


def test_check_interactions_no_interaction():
    result = check_interactions(["Paracetamol", "Loratadine"])
    assert result["found"] == []
    assert result["overall_severity"] == "none"


def test_check_interactions_multiple():
    result = check_interactions(["Aspirin", "Warfarin", "Ibuprofen"])
    assert len(result["found"]) >= 2
