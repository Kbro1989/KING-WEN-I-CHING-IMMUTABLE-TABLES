#!/usr/bin/env python3
"""
generate_superspecimen.py — Generator for the corrected superspecimen_test.pdf.

OUTPUT (original): superspecimen_test.pdf
  SHA256: 6987609fdf4b6ae9136c83059c02287b1ddf6f3b03778aa9370552fa6d74f8a4
  PROVENANCE: Original PDF was hand-authored (not produced by this script).
  Script and PDF do NOT reproduce identically — see generator_script_note
  in superspecimen_evidence.json. The original PDF remains the authoritative
  evidence artifact. This script is the declared generator reference.
"""

import os
from pathlib import Path

# Use forward slashes for Python on Windows
REPO_ROOT = Path(r"C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES")
OUTPUT = REPO_ROOT / "superspecimen_test.pdf"

# Python 3.11 WindowsApps python has PyMuPDF installed
# We use pymupdf (PyMuPDF 1.28.2) for PDF generation

import pymupdf

def build_superspecimen():
    """Create the corrected superspecimen PDF with actual rendered superscripts."""

    # Create a new PDF document
    doc = pymupdf.open()

    # Page dimensions: 612 x 792 points (US Letter)
    page_width = 612
    page_height = 792

    # Generate pages: one page per 26 entries (each entry = 1 base + 1 superscript pair)
    # Actually, each page has 26 entries with base and superscript side by side
    # Column: 26 letter pairs
    # Base at font_size 16, superscript at font_size 10
    # Base starts at x = 50 + i * 20 (20pt spacing)
    # Superscript at x = 50 + i * 20 (same x as base)

    page = doc.new_page(width=page_width, height=page_height)

    for i in range(26):
        char = chr(ord('a') + i)
        base_x = 50 + i * 20.0
        base_y = 200.0

        # Base glyph (font_size 16)
        page.insert_text(
            (base_x, base_y),
            char,
            fontname="helv",
            fontsize=16.0,
            color=(0, 0, 0)
        )

        # Superscript glyph (font_size 10) directly above base
        sup_y = base_y + 10.0  # 10pt above base
        page.insert_text(
            (base_x, sup_y),
            char,
            fontname="helv",
            fontsize=10.0,
            color=(0, 0, 0)
        )

    # Save the PDF
    doc.save(OUTPUT)
    doc.close()

    return OUTPUT

if __name__ == "__main__":
    path = build_superspecimen()
    print(f"Superspecimen generated: {path}")
    print(f"Size: {path.stat().st_size} bytes")
