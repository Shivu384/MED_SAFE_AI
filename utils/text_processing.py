"""Text processing utilities for MedSafe AI."""

import re


def sanitize_input(text: str) -> str:
    """Strip and limit user input to a safe length."""
    if not text:
        return ""
    return text.strip()[:5000]


def extract_lines(text: str) -> list[str]:
    """Split text into non-empty, stripped lines by newline or semicolon."""
    return [line.strip() for line in re.split(r"[\n;]", text) if line.strip()]


def title_case(text: str) -> str:
    """Capitalize each word in a symptom/drug name."""
    return " ".join(w.capitalize() for w in text.split())
