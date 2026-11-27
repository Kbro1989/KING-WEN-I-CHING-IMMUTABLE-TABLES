#!/usr/bin/env python3
"""
G8.6.5 — Extended specimen PDF generator.
Creates test PDFs with extended subscript notation:
  {m}_{a-z#}  (letters a-z + # symbol in subscript)
  {x}_{b-z}   (range verification)
  {t}_{a-b#c} (mixed range + symbol)
  {α}_{β-γ#}  (Greek letters + symbol)

The spec field name is literal_substr_output_name.
"""
import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

OUT = "extended_specimen_test.pdf"

CANVAS = canvas.Canvas(OUT, pagesize=letter)
PAGE_W, PAGE_H = letter
DPI = 300

# ---- Header block ----
def draw_header(canv, y):
    lines = [
        "G8.6.5 Extended Glyph-to-Structure Test Specimen",
        "Coordinated from: 2026-11-17T02:47:00Z (task 1 extraction)",
        "Spec: {m}_{a-z#} with letters a-z and # symbol in subscript",
        "Reference: arXiv 2605.30912 (house portal paper)",
        "",
        "Notes:",
        "  - Subscripts use a-z (Latin alphabet) + # (hash) symbol.",
        "  - Delimiters { } used for grouping; nested structures included.",
        "  - Vertical dashed guidance lines demonstrate baseline-relative attachment.",
        "  - Page coordinates are PDF points (bottom-left origin).",
    ]
    for i, line in enumerate(lines):
        y -= 24
        canv.drawString(24, y, line)
    y -= 24
    canv.drawString(24, y, "Aster count: 4. Probable delimiter candidates: {, }, a, b, c, …, z, #, m, L, x, t, α, β, γ.")

# ---- Draw guide lines ----
def draw_guidance(canv, cx, y_top, y_bottom, color="gray", width=0.5):
    canv.setStrokeColorRGB(0.5, 0.5, 0.5)
    canv.setLineWidth(0.5)
    canv.line(cx, y_top, cx, y_bottom)

# ---- Render page ----
def render_page(canv, page_no):
    draw_header(canv, PAGE_H - 24)

    # ---- Line 1: {m}_{a-z#} ----
    y = PAGE_H - 100
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y, "Line 1: {m}_{a-z#} — extended subscript with letters a-z and # symbol")
    y_ = PAGE_H - 80

    # Base glyph: m (left aligned)
    canv.setFont("Times-Roman", 18)
    canv.drawString(24, y, "m")
    # Subscript group start: {
    canv.setFont("Times-Roman", 10)
    canv.drawString(30, y - 4, "{")
    # Subscript text: a-z# (with label)
    canv.setFont("Times-Roman", 9)
    canv.drawString(36, y - 10, "a-z#")
    # Subscript group end: }
    canv.setFont("Times-Roman", 18)
    canv.drawString(30, y - 4, "}")

    # --- Add a coordinate annotation ---
    canv.setFont("Times-Roman", 8)
    canv.drawString(40, y - 20, "m @ (24, 60)")
    # Vertical rule above subscript for baseline reference
    draw_guidance(canv, 24, y, y + 12)
    # Vertical rule for subscript span
    draw_guidance(canv, 36, y - 4, y - 12, color="blue")

    # ---- Line 2: {x}_{b-z} ----
    y2 = y - 48
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y2, "Line 2: {x}_{b-z} — range verification (b through z)")
    # Draw {x}_{b-z}
    canv.setFont("Times-Roman", 16)
    canv.drawString(24, y2, "x")
    canv.setFont("Times-Roman", 9)
    canv.drawString(32, y2 - 8, "b-z")
    # Don't draw } on the same line — use a different layout for clarity
    canv.setFont("Times-Roman", 9)
    canv.drawString(36, y2 - 14, "b-z }")
    canv.setFont("Times-Roman", 8)
    canv.drawString(40, y2 - 14, "x @ (24, 60)")

    # ---- Line 3: {t}_{a-b#c} ----
    y3 = y2 - 40
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y3, "Line 3: {t}_{a-b#c} — mixed range and symbol")
    canv.setFont("Times-Roman", 16)
    canv.drawString(24, y3, "t")
    canv.setFont("Times-Roman", 8)
    canv.drawString(30, y3 - 10, "{")
    canv.setFont("Times-Roman", 9)
    canv.drawString(36, y3 - 20, "a-b#c")
    canv.setFont("Times-Roman", 16)
    canv.drawString(30, y3 - 4, "}")

    # ---- Line 4: {α}_{β-γ#} (Greek) ----
    y4 = y3 - 40
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y4, "Line 4: {α}_{β-γ#} — Greek letters + symbol")
    canv.setFont("Times-Roman", 16)
    canv.drawString(24, y4, "α")
    canv.setFont("Times-Roman", 9)
    canv.drawString(32, y4 - 10, "β-γ#")
    canv.setFont("Times-Roman", 9)
    canv.drawString(36, y4 - 14, "β-γ# }")

    # ---- Line 5: { } unpairable delimiter test ----
    y5 = y4 - 40
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y5, "Line 5: { } unpairable delimiter test — stray { with no matching }")
    canv.setFont("Times-Roman", 9)
    canv.drawString(24, y5 - 12, "{")
    canv.drawString(32, y5 - 16, "unpaired delimiter → UNRESOLVED")
    canv.setFont("Times-Roman", 8)
    canv.drawString(24, y5 - 26, "{ @ (24, 30)")

    # ---- Line 6: nested delimiters ----
    y6 = y5 - 40
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y6, "Line 6: nested delimiters {{{a}}} — three levels")
    canv.setFont("Times-Roman", 9)
    canv.drawString(24, y6 - 12, "{{{{a}}}}")
    canv.drawString(24, y6 - 24, "{{{{a}}}}")

    # ---- Line 7: multiline delimiter ----
    y7 = y6 - 40
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y7, "Line 7: multiline delimiter test")
    canv.setFont("Times-Roman", 9)
    canv.drawString(30, y7, "open on line 7")
    canv.drawString(30, y7 - 16, "continues on line 8")
    canv.drawString(30, y7 - 32, "closes on line 9")
    canv.setFont("Times-Roman", 9)
    canv.drawString(30, y7 - 50, "braced text")

    # ---- Line 7b: Extended superscript a-z (all letters with ^) ----
    y7b = y5 - 140
    canv.setFont("Times-Roman", 14)
    canv.drawString(24, y7b, "Line 7b: Extended series: {a}^, {b}^, {c}^, ..., {z}^ — every letter superscripted")
    # Render each letter as superscript
    canv.setFont("Times-Roman", 11)
    y7b_cur = y7b - 34
    letters = list('abcdefghijklmnopqrstuvwxyz')
    for i, letter in enumerate(letters):
        # Render {letter}^
        canv.drawString(24, y7b_cur, '{{' + letter + '}}^')
        y7b_cur -= 18
    # Add the sequence legend
    canv.setFont("Times-Roman", 8)
    canv.drawString(24, y7b_cur - 8, 'Sequence: {a}^, {b}^, {c}^, ..., {z}^')
    canv.drawString(24, y7b_cur - 16, 'Each letter individually superscripted')
    canv.drawString(24, y7b_cur - 28, 'Total: 26 letters rendered as superscripts')
    canv.setFont("Times-Roman", 9)
    canv.drawString(24, y7b_cur - 48, 'Source: JavaCode {a-z} -> superscript mapping')

    # ---- Line 8: close (same bracket on same line) ----
    y8 = y7b - 70
    canv.setFont("Times-Roman", 10)
    canv.drawString(24, y8, "]]")
    canv.setFont("Times-Roman", 10)
    canv.drawString(24, y8, "]])")

    # ---- Line 9: close (same bracket on same line) ----
    y9 = y8 - 16
    canv.setFont("Times-Roman", 10)
    canv.drawString(24, y9, "]]")

    canv.save()

if __name__ == "__main__":
    render_page(CANVAS, 1)
    print(f"Created {OUT}")
