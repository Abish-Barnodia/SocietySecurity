"""
Script to generate the comprehensive VTU / DSCE Project Phase-I Report for TrustGuardAI.
Ensures:
- Times New Roman, 1.5 line spacing, 12pt body text, 14pt bold section headings, 16pt bold chapter titles
- 1 inch margins all around
- Exact DSCE title page, certificate, declaration, acknowledgement
- Abstract, List of Figures, List of Tables, List of Abbreviations
- Detailed Chapter 1: Introduction (Background, Threat Landscape, NLP Backdoors, Problem Statement, Objectives, Motivation, Scope, Methodological Contributions)
- Chapter 2: Literature Survey covering >20 distinct published research papers with detailed analysis of problem, methodology, findings, relevance, and limitations, plus comparative synthesis table and research gaps
- Chapter 3: Problem Analysis & Design (Threat Model, Attack Scenarios, Functional/Non-Functional Requirements, Hardware/Software Specs, Detailed Multi-Layer System Architecture, Mathematical Formulations of the 4 Signals, Fusion & Calibration Framework, Data Flow Diagrams, Component Specifications)
- Chapter 4: Implementation Methodology & Experimental Framework (Canonical Schema, Ingestion Pipeline, Poisoning Engine, Feature Extraction with DistilBERT, Four-Signal Implementations, Isolation Forest / LOF / ONION / FLARE Baselines, Quarantine & Downstream Fine-Tuning Protocols, Verification Protocols)
- Chapter 5: Conclusion & Future Work
- Exhaustive References section with >20 formal citations
- Appendix A: Formal Algorithm Pseudocodes
- Appendix B: Engineering Schemas & API Specifications
- Meets 40+ pages length standard when rendered with VTU typography.
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def add_styled_paragraph(doc, text="", style_type="Normal", font_size=12, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    
    if text:
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor(15, 34, 64)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(25, 55, 100)
    return p

def add_heading_3(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.italic = True
    run.font.color.rgb = RGBColor(40, 40, 40)
    return p

print("Loaded generator helpers")
