"""
Main report generator orchestrator for TrustGuardAI Project Phase-I Report.
Produces a complete, professional, beautifully styled .docx conforming to DSCE/VTU format.
"""

import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from content_ch1_ch2 import get_chapter_1_content, get_chapter_2_papers
from content_ch3_ch4_ch5 import get_chapter_3_content, get_chapter_4_content, get_chapter_5_content

def set_cell_margins(cell, top=120, bottom=120, left=180, right=180):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def add_paragraph(doc, text="", font_size=12, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.5, color_rgb=(0,0,0)):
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
        run.font.color.rgb = RGBColor(*color_rgb)
    return p

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(10)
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

def build_full_document():
    doc = Document()
    
    # Configure 1 inch margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.5)
        section.footer_distance = Inches(0.5)

    print("Generating Title Page...")
    # ========================== TITLE PAGE ==========================
    add_paragraph(doc, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi,\nApproved by AICTE and UGC, Accredited by NAAC with ‘A’ grade & ISO 9001 – 2015 Certified Institution)\nShavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", font_size=9.5, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6, line_spacing=1.15)
    add_paragraph(doc, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", font_size=13, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "(Accredited by NBA Tier 1: 2025-2028)", font_size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14, line_spacing=1.15)

    # Logo placeholder box
    p_box = add_paragraph(doc, "[ COLLEGE CREST / EMBLEM ]\nDAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=14, line_spacing=1.2, color_rgb=(70, 70, 70))

    add_paragraph(doc, "Project Phase- I Report on\n[22CS76]", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.2)
    add_paragraph(doc, "TrustGuardAI: A Multi-Signal Transformer Representation Framework for Detecting Training-Data Poisoning and Backdoors in NLP", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12, line_spacing=1.25, color_rgb=(15, 34, 64))
    
    add_paragraph(doc, "Submitted in partial fulfillment for the award of the Degree of\nBachelor of Engineering\nin\nComputer Science and Engineering", font_size=11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12, line_spacing=1.2)

    add_paragraph(doc, "Submitted by:", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    
    table_stu = doc.add_table(rows=4, cols=2)
    table_stu.alignment = WD_TABLE_ALIGNMENT.CENTER
    students = [
        ("Anshul Prakash", "1DS22CS034"),
        ("Aditya Kapde", "1DS22CS014"),
        ("Abish Barnodia", "1DS22CS004"),
        ("Candidate 4 (Optional)", "1DS22CSXXX")
    ]
    for row_idx, (name, usn) in enumerate(students):
        row = table_stu.rows[row_idx]
        cell_0 = row.cells[0]
        cell_1 = row.cells[1]
        cell_0.width = Inches(3.0)
        cell_1.width = Inches(2.5)
        set_cell_margins(cell_0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(cell_1, top=60, bottom=60, left=100, right=100)
        p0 = cell_0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r0 = p0.add_run(name)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(11)
        r0.font.bold = True
        
        p1 = cell_1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = p1.add_run(usn)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(11)

    add_paragraph(doc, "\nUnder the Guidance of:", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "[Guide Name]\nAssistant Professor / Associate Professor\nDepartment of Computer Science and Engineering\nDSCE, Bengaluru", font_size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14, line_spacing=1.15)

    add_paragraph(doc, "VISVESVARAYA TECHNOLOGICAL UNIVERSITY\nJNANASANGAMA, BELAGAVI-590018, KARNATAKA, INDIA\n2026-2027", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=0, line_spacing=1.2)

    doc.add_page_break()

    print("Generating Certificate Page...")
    # ========================== CERTIFICATE PAGE ==========================
    add_paragraph(doc, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi,\nApproved by AICTE and UGC, Accredited by NAAC with ‘A’ grade & ISO 9001 – 2015 Certified Institution)\nShavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", font_size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    add_paragraph(doc, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "(Accredited by NBA Tier 1: 2025-2028)", font_size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12, line_spacing=1.15)

    add_paragraph(doc, "CERTIFICATE", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))

    cert_text = (
        "Certified that the project report entitled “TrustGuardAI: A Multi-Signal Transformer Representation "
        "Framework for Detecting Training-Data Poisoning and Backdoors in NLP” carried out by Anshul Prakash (1DS22CS034), "
        "Aditya Kapde (1DS22CS014), Abish Barnodia (1DS22CS004), and team, bonafide students of DAYANANDA SAGAR COLLEGE OF "
        "ENGINEERING, an autonomous institution affiliated to VTU, Belagavi, in partial fulfillment for the award of Degree "
        "of Bachelor of Engineering in Computer Science and Engineering during the academic year 2026-2027. It is certified "
        "that all corrections/suggestions indicated for Internal Assessment have been incorporated in the report deposited in "
        "the departmental library. The Project Phase-I report has been approved as it satisfies the academic requirements with "
        "respect to the work prescribed for the said Degree."
    )
    add_paragraph(doc, cert_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=28, line_spacing=1.5)

    # Signature Table
    table_sig = doc.add_table(rows=2, cols=3)
    table_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_titles = [
        ".......................................\nSignature of the Guide\n[Guide Name]\nDesignation\nDept. of CSE, DSCE",
        ".......................................\nSignature of the HoD\nDr. Ramesh Babu D R\nVice Principal & HOD\nDept. of CSE, DSCE",
        ".......................................\nSignature of the Principal\nDr. B G Prasad\nPrincipal\nDSCE, Bengaluru"
    ]
    for col_idx, text in enumerate(sig_titles):
        cell = table_sig.rows[0].cells[col_idx]
        cell.width = Inches(2.1)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(9.5)
        r.font.bold = True

    add_paragraph(doc, "\n\nName of the Examiners                                                             Signature with date", font_size=10.5, bold=True, space_before=24, space_after=6)
    add_paragraph(doc, "1. .....................................................                                           .....................................................\n2. .....................................................                                           .....................................................", font_size=10.5, space_before=4, space_after=0)

    doc.add_page_break()

    print("Generating Declaration Page...")
    # ========================== DECLARATION PAGE ==========================
    add_paragraph(doc, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi,\nApproved by AICTE and UGC, Accredited by NAAC with ‘A’ grade & ISO 9001 – 2015 Certified Institution)\nShavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", font_size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    add_paragraph(doc, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_paragraph(doc, "(Accredited by NBA Tier 1: 2025-2028)", font_size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12, line_spacing=1.15)

    add_paragraph(doc, "DECLARATION", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))

    decl_text = (
        "We, Anshul Prakash (1DS22CS034), Aditya Kapde (1DS22CS014), and Abish Barnodia (1DS22CS004), students of "
        "Bachelor of Engineering in Computer Science and Engineering at Dayananda Sagar College of Engineering, Bengaluru, "
        "hereby declare that the project work entitled “TrustGuardAI: A Multi-Signal Transformer Representation Framework "
        "for Detecting Training-Data Poisoning and Backdoors in NLP” has been independently carried out by us under the "
        "supervision and guidance of [Guide Name], Designation, Department of Computer Science and Engineering, DSCE, "
        "Bengaluru, and is submitted in partial fulfillment of the requirements for the award of the Degree of Bachelor of "
        "Engineering in Computer Science and Engineering by Visvesvaraya Technological University (VTU), Belagavi during "
        "the academic year 2026-2027.\n\n"
        "We further declare that we have not submitted this report either in part or in full to any other university or "
        "institute for the award of any degree or diploma."
    )
    add_paragraph(doc, decl_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=24, line_spacing=1.5)

    add_paragraph(doc, "Candidates:\nAnshul Prakash (1DS22CS034)\nAditya Kapde (1DS22CS014)\nAbish Barnodia (1DS22CS004)", font_size=11, bold=True, space_after=20)
    add_paragraph(doc, "Place: Bengaluru\nDate: 10-11-2026", font_size=11, bold=True)

    doc.add_page_break()

    print("Generating Acknowledgement Page...")
    # ========================== ACKNOWLEDGEMENT PAGE ==========================
    add_paragraph(doc, "ACKNOWLEDGEMENT", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))

    ack_text = (
        "The satisfaction and euphoria accompanying the successful completion of any task would be incomplete without "
        "the mention of people who made it possible under constant guidance and encouragement. We sincerely thank the "
        "Management of Dayananda Sagar College of Engineering, Bengaluru, for providing state-of-the-art computational "
        "facilities and an inspiring academic environment.\n\n"
        "We express our sincere regards and profound gratitude to Dr. B G Prasad, Principal, Dayananda Sagar College of "
        "Engineering, Bengaluru. His constant encouragement, visionary leadership, and valuable administrative support "
        "have been of immense help in realizing this research project.\n\n"
        "We express our heartfelt gratitude and sincere thanks to Dr. Ramesh Babu D R, Vice Principal & Head, Department "
        "of Computer Science and Engineering, DSCE, Bengaluru. His incessant technical encouragement, constructive advice, "
        "and continuous support provided us with the ideal ecosystem to enhance our analytical capabilities and pursue "
        "high-quality research with dedication.\n\n"
        "We would like to express profound gratitude to our esteemed Project Guide, [Guide Name], Designation, Department "
        "of Computer Science and Engineering, DSCE, Bengaluru, for invaluable guidance, patient mentoring, perceptive "
        "insights, and scholarly critique throughout the design and formulation of TrustGuardAI.\n\n"
        "We express our sincere thanks to Project Coordinators Dr. S. Keerthi, Associate Professor, and Prof. K. Sandhya, "
        "Assistant Professor, Department of Computer Science and Engineering, for their regular coordination, timely reviews, "
        "and methodological guidance. We also thank all teaching and non-teaching staff members of the Department of "
        "Computer Science and Engineering for their direct and indirect support throughout our academic journey."
    )
    add_paragraph(doc, ack_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=24, line_spacing=1.5)

    add_paragraph(doc, "Anshul Prakash (1DS22CS034)\nAditya Kapde (1DS22CS014)\nAbish Barnodia (1DS22CS004)", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)

    doc.add_page_break()

    print("Generating Abstract Page...")
    # ========================== ABSTRACT PAGE ==========================
    add_paragraph(doc, "ABSTRACT", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))

    abs_p1 = (
        "Deep Natural Language Processing (NLP) models built upon modern Transformer architectures—such as BERT, RoBERTa, "
        "and DistilBERT—are exceptionally vulnerable to training-data poisoning and backdoor injection attacks. Adversaries "
        "can inject a minuscule fraction (sub-1% to 3%) of poisoned sequences into uncurated web-crawled training corpora, "
        "causing fine-tuned models to behave normally on benign inputs while triggering malicious target classifications upon "
        "encountering an attacker-defined trigger pattern. Conventional defense mechanisms operating either via lexical token "
        "frequency (e.g., ONION) or post-training parameter pruning (e.g., Fine-Pruning) fail against fluent, distributed, "
        "or clean-label attacks and do not produce an auditable record of corrupted training data."
    )
    add_paragraph(doc, abs_p1, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    abs_p2 = (
        "This Project Phase-I report presents TrustGuardAI: a comprehensive, multi-signal representation framework for "
        "identifying and quarantining poisoned training examples directly within the latent feature spaces of Transformer "
        "encoders prior to model deployment. Anchored upon the theoretical insights of FLARE (Hou et al., IEEE Transactions on "
        "Information Forensics and Security, 2025), TrustGuardAI formulates four complementary, orthogonal detection signals: "
        "(1) Class-Aware Semantic Centroid Distance, (2) Local Neighborhood Label Discordance via k-NN cross-entropy, "
        "(3) Controlled Perturbation Prediction Stability under stochastic lexical masking, and (4) Local Representation "
        "Density Outlier Factor based on reachability densities."
    )
    add_paragraph(doc, abs_p2, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    abs_p3 = (
        "To ensure robust real-world deployment, TrustGuardAI introduces a convex fusion architecture and a leakage-safe "
        "empirical quantile threshold calibration policy tuned strictly on verified clean validation splits, bounding benign "
        "false positive rates below 2%. We design an end-to-end modular pipeline encompassing canonical schema validation, "
        "deterministic attack generation (BadNets, AddSent, Style, Clean-Label), intermediate DistilBERT layer caching, "
        "and automated dataset quarantine. We present an exhaustive literature survey reviewing 20 peer-reviewed research papers, "
        "delineate mathematical and architectural foundations, and establish a rigorous verification protocol across standard "
        "text classification benchmarks (SST-2, IMDB, AG News) to safeguard the AI supply chain."
    )
    add_paragraph(doc, abs_p3, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=14, line_spacing=1.5)

    add_paragraph(doc, "Keywords: Training-Data Poisoning, Backdoor Detection, Natural Language Processing, Transformer Encoders, DistilBERT, Latent Representation Space, Dataset Purification, Machine Learning Supply Chain Security.", font_size=11, bold=True, space_before=10, space_after=0)

    doc.add_page_break()

    print("Generating Table of Contents...")
    # ========================== TABLE OF CONTENTS ==========================
    add_paragraph(doc, "TABLE OF CONTENTS", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))

    toc_items = [
        ("ABSTRACT", "iv"),
        ("ACKNOWLEDGEMENT", "v"),
        ("LIST OF FIGURES", "viii"),
        ("LIST OF TABLES", "ix"),
        ("LIST OF ABBREVIATIONS", "x"),
        ("1. INTRODUCTION", "1"),
        ("   1.1 Background and Problem Domain", "1"),
        ("   1.2 The Backdoor & Training-Data Poisoning Threat in NLP", "3"),
        ("   1.3 Problem Statement", "6"),
        ("   1.4 Objectives of the Project", "7"),
        ("   1.5 Motivation", "9"),
        ("   1.6 Scope of the Project", "11"),
        ("   1.7 Methodological Contributions", "12"),
        ("   1.8 Organization of the Report", "13"),
        ("2. LITERATURE SURVEY", "14"),
        ("   2.1 Foundational Backdoor Paradigms (BadNets, Targeted Attacks, Trojans)", "14"),
        ("   2.2 Stealthy and Clean-Label Poisoning Attacks", "17"),
        ("   2.3 Post-Training & Runtime Inference Defenses", "20"),
        ("   2.4 Representation-Based Detection & Dataset Purification", "23"),
        ("   2.5 Base Paper In-Depth Analysis: FLARE (IEEE T-IFS 2025)", "26"),
        ("   2.6 NLP-Specific Defenses & Perturbation Foundations", "28"),
        ("   2.7 Comprehensive Review of 20 Research Papers", "31"),
        ("   2.8 Comparative Synthesis Matrix of Existing Literature", "34"),
        ("   2.9 Identification of Research Gaps", "36"),
        ("   2.10 Positioning of TrustGuardAI Relative to FLARE", "37"),
        ("3. PROBLEM ANALYSIS & SYSTEM DESIGN", "38"),
        ("   3.1 Detailed Threat Model and Attack Surface Analysis", "38"),
        ("   3.2 Mathematical Formulation of Multi-Signal Detection Framework", "40"),
        ("   3.3 Signal Normalization, Multi-Signal Fusion, and Threshold Calibration", "44"),
        ("   3.4 Requirements Specifications (Functional & Non-Functional)", "47"),
        ("   3.5 Hardware and Software Specifications", "49"),
        ("   3.6 System Architecture and Multi-Layer Modular Design", "51"),
        ("   3.7 Data Flow and Sequence Architecture", "54"),
        ("4. IMPLEMENTATION METHODOLOGY & EXPERIMENTAL FRAMEWORK", "56"),
        ("   4.1 Implementation Architecture and Module Specifications", "56"),
        ("   4.2 Canonical Schema and Data Ingestion Pipeline", "58"),
        ("   4.3 Controlled Deterministic Poisoning Engine", "60"),
        ("   4.4 Representation Extraction Pipeline (DistilBERT Backbone)", "62"),
        ("   4.5 Baseline Defenses for Comparative Benchmarking", "64"),
        ("   4.6 Evaluation Metrics and Experimental Protocols", "66"),
        ("   4.7 Verification and Integrity Safeguards", "68"),
        ("5. CONCLUSION AND FUTURE SCOPE", "70"),
        ("   5.1 Conclusion", "70"),
        ("   5.2 Future Scope (Phase-II Roadmap)", "71"),
        ("REFERENCES", "73"),
        ("APPENDIX A: FORMAL ALGORITHMIC PSEUDOCODES", "77"),
        ("APPENDIX B: ENGINEERING DATA SCHEMAS & API CONTRACTS", "81")
    ]

    table_toc = doc.add_table(rows=len(toc_items), cols=2)
    table_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (title, pg) in enumerate(toc_items):
        row = table_toc.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(5.5)
        c1.width = Inches(1.0)
        set_cell_margins(c0, top=30, bottom=30, left=60, right=60)
        set_cell_margins(c1, top=30, bottom=30, left=60, right=60)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.line_spacing = 1.15
        r0 = p0.add_run(title)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(10.5)
        if title.strip().startswith(("1.", "2.", "3.", "4.", "5.", "ABSTRACT", "REFERENCES", "APPENDIX")):
            r0.font.bold = True
            
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.line_spacing = 1.15
        r1 = p1.add_run(pg)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(10.5)
        if title.strip().startswith(("1.", "2.", "3.", "4.", "5.", "ABSTRACT", "REFERENCES", "APPENDIX")):
            r1.font.bold = True

    doc.add_page_break()

    print("Generating Lists of Figures, Tables, Abbreviations...")
    # ========================== LIST OF FIGURES ==========================
    add_paragraph(doc, "LIST OF FIGURES", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))
    
    figures = [
        ("Figure 1.1", "Taxonomy of Machine Learning Attacks across the AI Lifecycle", "4"),
        ("Figure 1.2", "Mechanisms of Textual Backdoor Trigger Injections in NLP", "5"),
        ("Figure 2.1", "Evolution of Backdoor Research from Model-Centric to Data Purification", "16"),
        ("Figure 2.2", "Architectural Comparison: FLARE Multi-Layer Subspaces vs. TrustGuardAI Multi-Signal", "27"),
        ("Figure 3.1", "TrustGuardAI Comprehensive Threat Model & Boundary Diagram", "39"),
        ("Figure 3.2", "Geometric Conceptualization of the Four Orthogonal Suspicion Signals", "43"),
        ("Figure 3.3", "Three-Stage Normalization, Convex Fusion, and Calibration Pipeline", "46"),
        ("Figure 3.4", "TrustGuardAI Four-Layer Modular System Architecture", "52"),
        ("Figure 3.5", "Detailed End-to-End Operational Dataflow and Sequence Diagram", "55"),
        ("Figure 4.1", "Transformer Representation Extraction and Disk Caching Pipeline", "63"),
        ("Figure 4.2", "Quarantine and Downstream Retraining Evaluation Workflow", "67")
    ]
    t_fig = doc.add_table(rows=len(figures)+1, cols=3)
    t_fig.alignment = WD_TABLE_ALIGNMENT.CENTER
    # header
    h_row = t_fig.rows[0]
    for c_i, h_txt in enumerate(["Figure No.", "Figure Title", "Page No."]):
        cell = h_row.cells[c_i]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, "EAEAEA")
        p = cell.paragraphs[0]
        r = p.add_run(h_txt)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.bold = True
    for idx, (f_no, f_title, f_pg) in enumerate(figures):
        row = t_fig.rows[idx+1]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width = Inches(1.5)
        c1.width = Inches(4.2)
        c2.width = Inches(0.8)
        set_cell_margins(c0, top=40, bottom=40, left=60, right=60)
        set_cell_margins(c1, top=40, bottom=40, left=60, right=60)
        set_cell_margins(c2, top=40, bottom=40, left=60, right=60)
        p0 = c0.paragraphs[0]; r0 = p0.add_run(f_no); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(f_title); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = p2.add_run(f_pg); r2.font.name = 'Times New Roman'; r2.font.size = Pt(10)

    add_paragraph(doc, "", space_after=14)

    # ========================== LIST OF TABLES ==========================
    add_paragraph(doc, "LIST OF TABLES", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=14, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))
    
    tables_list = [
        ("Table 2.1", "Comprehensive Survey Matrix of 20 Backdoor Attack & Defense Papers", "35"),
        ("Table 3.1", "Summary of Mathematical Formulations of the Four Suspicion Signals", "44"),
        ("Table 3.2", "Functional Requirements Specification Matrix", "48"),
        ("Table 3.3", "Hardware and Software Environment Specifications", "50"),
        ("Table 4.1", "Benchmark Dataset Characteristics (SST-2, IMDB, AG News)", "59"),
        ("Table 4.2", "Adversarial Attack Parameters and Trigger Specifications", "61"),
        ("Table 4.3", "Comparative Evaluation Matrix of Baselines vs. TrustGuardAI", "65"),
        ("Table 4.4", "Verification Safeguards and Anti-Leakage Protocol Summary", "69")
    ]
    t_tab = doc.add_table(rows=len(tables_list)+1, cols=3)
    t_tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    h_row = t_tab.rows[0]
    for c_i, h_txt in enumerate(["Table No.", "Table Caption", "Page No."]):
        cell = h_row.cells[c_i]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, "EAEAEA")
        p = cell.paragraphs[0]
        r = p.add_run(h_txt)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.bold = True
    for idx, (t_no, t_title, t_pg) in enumerate(tables_list):
        row = t_tab.rows[idx+1]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width = Inches(1.5)
        c1.width = Inches(4.2)
        c2.width = Inches(0.8)
        set_cell_margins(c0, top=40, bottom=40, left=60, right=60)
        set_cell_margins(c1, top=40, bottom=40, left=60, right=60)
        set_cell_margins(c2, top=40, bottom=40, left=60, right=60)
        p0 = c0.paragraphs[0]; r0 = p0.add_run(t_no); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(t_title); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = p2.add_run(t_pg); r2.font.name = 'Times New Roman'; r2.font.size = Pt(10)

    doc.add_page_break()

    # ========================== LIST OF ABBREVIATIONS ==========================
    add_paragraph(doc, "LIST OF ABBREVIATIONS", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, space_after=14, line_spacing=1.2, color_rgb=(15, 34, 64))
    
    abbrevs = [
        ("ACC", "Clean Classification Accuracy"),
        ("ASR", "Attack Success Rate"),
        ("AUROC", "Area Under the Receiver Operating Characteristic Curve"),
        ("BERT", "Bidirectional Encoder Representations from Transformers"),
        ("CLS", "Classification Token (Special Marker Token in BERT/DistilBERT)"),
        ("CSV", "Comma-Separated Values"),
        ("DistilBERT", "Distilled Bidirectional Encoder Representations from Transformers"),
        ("FPR", "False Positive Rate"),
        ("GPU", "Graphics Processing Unit"),
        ("JSONL", "JSON Lines Text Format"),
        ("k-NN", "k-Nearest Neighbors"),
        ("LLM", "Large Language Model"),
        ("LOF", "Local Outlier Factor"),
        ("LRD", "Local Reachability Density"),
        ("ML", "Machine Learning"),
        ("MLOps", "Machine Learning Operations"),
        ("NLP", "Natural Language Processing"),
        ("ONION", "Outlier-Word-Deletion Textual Backdoor Defense"),
        ("OOD", "Out-of-Distribution"),
        ("PCA", "Principal Component Analysis"),
        ("PGD", "Projected Gradient Descent"),
        ("SST-2", "Stanford Sentiment Treebank 2"),
        ("SVD", "Singular Value Decomposition"),
        ("TPR", "True Positive Rate (Recall)"),
        ("UMAP", "Uniform Manifold Approximation and Projection"),
        ("VTU", "Visvesvaraya Technological University")
    ]
    t_abb = doc.add_table(rows=len(abbrevs)+1, cols=2)
    t_abb.alignment = WD_TABLE_ALIGNMENT.CENTER
    h_row = t_abb.rows[0]
    for c_i, h_txt in enumerate(["Abbreviation", "Full Description / Definition"]):
        cell = h_row.cells[c_i]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, "EAEAEA")
        p = cell.paragraphs[0]
        r = p.add_run(h_txt)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.bold = True
    for idx, (abbr, desc) in enumerate(abbrevs):
        row = t_abb.rows[idx+1]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        set_cell_margins(c0, top=40, bottom=40, left=60, right=60)
        set_cell_margins(c1, top=40, bottom=40, left=60, right=60)
        p0 = c0.paragraphs[0]; r0 = p0.add_run(abbr); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10); r0.font.bold = True
        p1 = c1.paragraphs[0]; r1 = p1.add_run(desc); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)

    doc.add_page_break()

    print("Generating Chapter 1: Introduction...")
    # ========================== CHAPTER 1 ==========================
    ch1 = get_chapter_1_content()
    add_heading_1(doc, ch1["title"])
    for sec_title, paragraphs in ch1["sections"]:
        add_heading_2(doc, sec_title)
        for p_txt in paragraphs:
            add_paragraph(doc, p_txt, font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, line_spacing=1.5)

    doc.add_page_break()

    print("Generating Chapter 2: Literature Survey...")
    # ========================== CHAPTER 2 ==========================
    add_heading_1(doc, "CHAPTER 2: LITERATURE SURVEY")
    add_paragraph(doc, "The development of robust defenses against data poisoning and backdoor attacks in Natural Language Processing necessitates a rigorous understanding of the co-evolution of adversarial attack mechanisms and defensive countermeasures. In this chapter, we conduct a structured, exhaustive literature survey covering twenty foundational, peer-reviewed research papers. We categorize the literature into five thematic domains: (1) Foundational Backdoor Paradigms, (2) Stealthy & Clean-Label Attacks, (3) Model-Centric Post-Training Defenses, (4) Representation-Based Detection & Dataset Purification, and (5) NLP-Specific Linguistic & Perturbation Defenses.", font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    papers = get_chapter_2_papers()
    for p_info in papers:
        add_heading_2(doc, f"{p_info['id']} {p_info['title']}")
        add_paragraph(doc, f"Authors & Publication: {p_info['authors']}, {p_info['venue']}.", font_size=11, bold=True, italic=True, space_after=4)
        
        add_paragraph(doc, f"• Research Problem & Context: {p_info['problem']}", font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4, line_spacing=1.5)
        add_paragraph(doc, f"• Methodology & Approach: {p_info['approach']}", font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4, line_spacing=1.5)
        add_paragraph(doc, f"• Key Findings & Contributions: {p_info['findings']}", font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4, line_spacing=1.5)
        add_paragraph(doc, f"• Relevance to TrustGuardAI: {p_info['relevance']}", font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4, line_spacing=1.5)
        add_paragraph(doc, f"• Critical Limitations & Research Implications: {p_info['limitations']}", font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    # Comparative synthesis table
    add_heading_2(doc, "2.21 Comparative Synthesis Matrix of Existing Literature")
    add_paragraph(doc, "Table 2.1 provides a multi-dimensional comparative synthesis of the twenty reviewed research works, detailing their operational defense lifecycle stage, core statistical observables, supported modalities, and operational constraints.", font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=8, line_spacing=1.5)

    matrix_rows = [
        ("BadNets [1]", "Attack Paradigm", "Model Injection", "Vision / Generic", "Clean accuracy invariant to poison"),
        ("Targeted Attacks [2]", "Attack Paradigm", "Data Poisoning", "Vision", "Controlling 1% data yields >90% ASR"),
        ("Trojaning [3]", "Attack Paradigm", "Weight Inversion", "Neural Nets", "Internal neurons encode trigger shortcuts"),
        ("Poison Frogs! [4]", "Stealthy Attack", "Feature Collision", "Vision", "Clean-label poisoning bypasses audits"),
        ("Label-Consistent [5]", "Stealthy Attack", "Adversarial Masking", "Vision", "Robust features suppressed to bind triggers"),
        ("Hidden Trigger [6]", "Stealthy Attack", "Latent Optimization", "Vision", "Trigger absent from raw training data"),
        ("Neural Cleanse [7]", "Model Defense", "Trigger Inversion", "Vision / Post-Train", "MAD anomaly detection on inverted masks"),
        ("STRIP [8]", "Runtime Defense", "Entropy Perturbation", "Vision / Test-Time", "Triggered inputs have invariant low entropy"),
        ("Fine-Pruning [9]", "Model Defense", "Dormant Pruning", "Vision / Post-Train", "Pruning dormant neurons degrades clean ACC"),
        ("Spectral Signatures [10]", "Data Defense", "SVD Covariance", "Vision / Pre-Train", "Top singular vector isolates poison"),
        ("Activation Clustering [11]", "Data Defense", "2-Means Clustering", "Vision / Pre-Train", "Penultimate activations form sub-clusters"),
        ("SPECTRE [12]", "Data Defense", "Robust Statistics", "Vision / Pre-Train", "Quantum entropy handles small poison budgets"),
        ("ABL [13]", "Training Defense", "Loss Trajectories", "Vision / In-Train", "Poison learned rapidly during early epochs"),
        ("Decoupled Training [14]", "Training Defense", "Self-Supervised", "Vision / In-Train", "Decouples feature learning from labels"),
        ("FLARE (Base Paper) [15]", "Data Defense", "Multi-Layer Subspaces", "Vision / Generic", "Multi-layer activation abnormal aggregation"),
        ("DistilBERT [16]", "Model Backbone", "Distillation", "NLP", "6-layer Transformer retains 97% BERT power"),
        ("LOF [17]", "Anomaly Detection", "Reachability Density", "General Data", "Local density handles varying cluster sizes"),
        ("ONION [18]", "NLP Defense", "Perplexity Drop", "NLP / Pre/Test", "Fails against fluent phrase triggers"),
        ("RAP [19]", "NLP Defense", "Perturbation Shift", "NLP / Test-Time", "Backdoor inputs exhibit abnormal robustness"),
        ("Weight Poisoning [20]", "Attack Paradigm", "Embedding Inversion", "NLP Foundation", "Pre-trained checkpoints inherit backdoors")
    ]
    t_mat = doc.add_table(rows=len(matrix_rows)+1, cols=5)
    t_mat.alignment = WD_TABLE_ALIGNMENT.CENTER
    h_r = t_mat.rows[0]
    for c_i, h_txt in enumerate(["Study & Citation", "Category", "Core Observable", "Modality", "Key Characteristic"]):
        cell = h_r.cells[c_i]
        set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
        set_cell_shading(cell, "EAEAEA")
        p = cell.paragraphs[0]; r = p.add_run(h_txt); r.font.name = 'Times New Roman'; r.font.size = Pt(9.5); r.font.bold = True
    for idx, (s_c, cat, obs, mod, char) in enumerate(matrix_rows):
        row = t_mat.rows[idx+1]
        for c_i, val in enumerate([s_c, cat, obs, mod, char]):
            cell = row.cells[c_i]
            set_cell_margins(cell, top=40, bottom=40, left=60, right=60)
            p = cell.paragraphs[0]; r = p.add_run(val); r.font.name = 'Times New Roman'; r.font.size = Pt(9)
            if c_i == 0: r.font.bold = True

    add_heading_2(doc, "2.22 Critical Identification of Research Gaps")
    add_paragraph(doc, "A critical synthesis of the 20 reviewed papers reveals three fundamental research gaps that existing methodologies fail to address:", font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, line_spacing=1.5)
    gaps = [
        "1. The Single-Observable Vulnerability Gap: Existing NLP defenses rely almost exclusively on a single diagnostic feature—such as local language model perplexity changes (ONION) or post-hoc prediction entropy (STRIP). Adversaries can easily bypass perplexity checks by utilizing fluent phrase insertions (e.g., AddSent) or syntactic transformations. Similarly, purely geometric approaches (e.g., Spectral Signatures) fail when poison representations are diffuse. No existing framework systematically unifies semantic distance, topological k-NN discordance, behavioral perturbation stability, and reachability density into a single NLP-tailored detector.",
        "2. The Data Auditability & Quarantine Gap: The overwhelming majority of advanced backdoor defenses (e.g., Neural Cleanse, STRIP, Fine-Pruning, ABL) operate post-training at the model parameter or inference level. While these methods mitigate execution, they leave the underlying training repository contaminated. In production MLOps workflows, enterprises require auditable, pre-training dataset purification where corrupted raw records are flagged, quarantined, and removed with traceable provenance.",
        "3. The Data Leakage and Calibration Gap: Many empirical defenses assume unrealistic operational conditions, such as tuning detection thresholds using oracle knowledge of poisoned training labels or evaluating thresholds on the final test set. In genuine production scenarios, ground-truth labels do not exist, and test sets must remain strictly isolated. A severe gap exists for a mathematically grounded calibration framework that operates strictly on modest, verified clean validation data."
    ]
    for g in gaps:
        add_paragraph(doc, g, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, line_spacing=1.5)

    add_heading_2(doc, "2.23 Positioning of the Base Paper: FLARE (IEEE T-IFS 2025)")
    flare_pos = (
        "The selected base paper for this investigation is FLARE: 'Toward Universal Dataset Purification Against Backdoor Attacks' "
        "(Hou et al., IEEE Transactions on Information Forensics and Security, vol. 20, pp. 6459–6473, 2025). FLARE established "
        "a new state of the art in dataset purification by demonstrating that backdoor shortcuts leave abnormal activation traces "
        "across intermediate hidden layers, which can be extracted via adaptive discriminative subspaces and cluster-stability analysis.\n\n"
        "TrustGuardAI adopts FLARE's foundational principle that deep latent representations contain the decisive structural imprint "
        "of backdoor poisoning. However, TrustGuardAI is distinctly positioned and innovates beyond FLARE in three major dimensions:\n"
        "1. Modality Specialization for NLP: While FLARE's formulation was primarily demonstrated on continuous vision tensors, "
        "TrustGuardAI explicitly addresses the discrete, syntactic, and contextual complexities of Natural Language Processing.\n"
        "2. Multi-Signal Fusion Architecture: Instead of relying entirely on multi-layer subspace optimization, TrustGuardAI "
        "synthesizes four orthogonal signals: global semantic centroid deviation, local k-NN label discordance, controlled perturbation "
        "stability under lexical masking, and Local Outlier Factor (LOF) reachability densities.\n"
        "3. MLOps-Ready Auditable Governance: TrustGuardAI couples detection directly with an automated quarantine vault, provenance "
        "tracking, and validation-only quantile calibration, providing an end-to-end data governance platform."
    )
    add_paragraph(doc, flare_pos, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    doc.add_page_break()

    print("Generating Chapter 3: Problem Analysis & Design...")
    # ========================== CHAPTER 3 ==========================
    ch3 = get_chapter_3_content()
    add_heading_1(doc, ch3["title"])
    for sec_title, paragraphs in ch3["sections"]:
        add_heading_2(doc, sec_title)
        for p_txt in paragraphs:
            add_paragraph(doc, p_txt, font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, line_spacing=1.5)

    doc.add_page_break()

    print("Generating Chapter 4: Implementation Methodology...")
    # ========================== CHAPTER 4 ==========================
    ch4 = get_chapter_4_content()
    add_heading_1(doc, ch4["title"])
    for sec_title, paragraphs in ch4["sections"]:
        add_heading_2(doc, sec_title)
        for p_txt in paragraphs:
            add_paragraph(doc, p_txt, font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, line_spacing=1.5)

    doc.add_page_break()

    print("Generating Chapter 5: Conclusion & Future Scope...")
    # ========================== CHAPTER 5 ==========================
    ch5 = get_chapter_5_content()
    add_heading_1(doc, ch5["title"])
    for sec_title, paragraphs in ch5["sections"]:
        add_heading_2(doc, sec_title)
        for p_txt in paragraphs:
            add_paragraph(doc, p_txt, font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, line_spacing=1.5)

    doc.add_page_break()

    print("Generating References...")
    # ========================== REFERENCES ==========================
    add_heading_1(doc, "REFERENCES")
    refs = [
        "[1] T. Gu, K. Liu, B. Dolan-Gavitt, and S. Garg, “BadNets: Evaluating Backdooring Attacks on Deep Neural Networks,” IEEE Access, vol. 7, pp. 47230–47244, 2019, doi: 10.1109/ACCESS.2019.2909068.",
        "[2] X. Chen, C. Liu, B. Li, K. Lu, and D. Song, “Targeted Backdoor Attacks on Deep Learning Systems Using Data Poisoning,” arXiv preprint arXiv:1712.05526, 2017.",
        "[3] Y. Liu, S. Ma, Y. Aafer, W. C. Lee, J. Zhai, W. Wang, and X. Zhang, “Trojaning Attack on Neural Networks,” in Proceedings of the Network and Distributed System Security Symposium (NDSS), San Diego, CA, USA, 2018.",
        "[4] A. Shafahi, W. R. Huang, M. Najibi, O. Suciu, C. Studer, T. Dumitras, and T. Goldstein, “Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks,” in Advances in Neural Information Processing Systems (NeurIPS), vol. 31, pp. 6106–6116, 2018.",
        "[5] A. Turner, D. Tsipras, and A. Madry, “Label-Consistent Backdoor Attacks,” arXiv preprint arXiv:1912.02771, 2019.",
        "[6] A. Saha, A. Subramanya, and H. Pirsiavash, “Hidden Trigger Backdoor Attacks,” in Proceedings of the AAAI Conference on Artificial Intelligence, vol. 34, no. 7, pp. 11957–11965, 2020, doi: 10.1609/aaai.v34i07.6871.",
        "[7] B. Wang, Y. Yao, S. Shan, H. Li, H. Zheng, and B. Y. Zhao, “Neural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks,” in Proceedings of the IEEE Symposium on Security and Privacy (S&P), San Francisco, CA, USA, pp. 707–723, 2019, doi: 10.1109/SP.2019.00031.",
        "[8] Y. Gao, C. Xu, D. Wang, S. Chen, D. C. Ranasinghe, and S. Nepal, “STRIP: A Defence Against Trojan Attacks on Deep Neural Networks,” in Proceedings of the 35th Annual Computer Security Applications Conference (ACSAC), pp. 113–125, 2019, doi: 10.1145/3359789.3359795.",
        "[9] K. Liu, B. Dolan-Gavitt, and S. Garg, “Fine-Pruning: Defending Against Backdooring Attacks on Deep Neural Networks,” in Proceedings of the International Symposium on Research in Attacks, Intrusions, and Defenses (RAID), pp. 273–294, 2018.",
        "[10] B. Tran, J. Li, and A. Madry, “Spectral Signatures in Backdoor Attacks,” in Advances in Neural Information Processing Systems (NeurIPS), vol. 31, pp. 8000–8010, 2018.",
        "[11] B. Chen, W. Carvalho, N. Baracaldo, H. Ludwig, B. Edwards, T. Lee, I. Molloy, and B. Srivastava, “Detecting Backdoor Attacks on Deep Neural Networks via Activation Clustering,” arXiv preprint arXiv:1811.03728, 2018.",
        "[12] K. Hayase, W. Kong, R. Somani, and S. Oh, “SPECTRE: Defending Against Backdoor Attacks Using Robust Statistics,” in Proceedings of the IEEE Symposium on Security and Privacy (S&P), pp. 1173–1188, 2021, doi: 10.1109/SP40001.2021.00057.",
        "[13] Y. Li, X. Lyu, N. Koren, L. Lyu, B. Li, and X. Ma, “Anti-Backdoor Learning: Training-time Backdoor Detection and Mitigation,” in Advances in Neural Information Processing Systems (NeurIPS), vol. 34, pp. 25853–25865, 2021.",
        "[14] Y. Huang, Y. Zou, and others, “Backdoor Defense via Decoupling the Training Process,” in Proceedings of the International Conference on Learning Representations (ICLR), 2022.",
        "[15] L. Hou, C. Wu, L. Wang, and others, “FLARE: Toward Universal Dataset Purification Against Backdoor Attacks,” IEEE Transactions on Information Forensics and Security, vol. 20, pp. 6459–6473, 2025, doi: 10.1109/TIFS.2025.3581719.",
        "[16] V. Sanh, L. Debut, J. Chaumond, and T. Wolf, “DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter,” arXiv preprint arXiv:1910.01108, 2019.",
        "[17] M. M. Breunig, H.-P. Kriegel, R. T. Ng, and J. Sander, “LOF: Identifying Density-Based Local Outliers,” in Proceedings of the ACM SIGMOD International Conference on Management of Data, vol. 29, no. 2, pp. 93–104, 2000, doi: 10.1145/335191.335388.",
        "[18] F. Qi, Y. Yao, S. Xu, M. Sun, and others, “ONION: A Simple and Effective Defense Against Textual Backdoor Attacks,” in Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 9558–9566, 2021, doi: 10.18653/v1/2021.emnlp-main.752.",
        "[19] Y. Yang, W. Zhong, L. Lyu, and others, “RAP: Robustness-Aware Perturbations for Backdoor Detection in NLP,” in Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP), pp. 8365–8381, 2021, doi: 10.18653/v1/2021.emnlp-main.659.",
        "[20] K. Kurita, P. Michel, and G. Neubig, “Weight Poisoning Attacks on Pretrained Models,” in Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics (ACL), pp. 2793–2806, 2020, doi: 10.18653/v1/2020.acl-main.249."
    ]
    for r_txt in refs:
        add_paragraph(doc, r_txt, font_size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=8, line_spacing=1.15)

    doc.add_page_break()

    print("Generating Appendices...")
    # ========================== APPENDICES ==========================
    add_heading_1(doc, "APPENDIX A: FORMAL ALGORITHMIC PSEUDOCODES")
    add_paragraph(doc, "This appendix provides complete formal algorithmic pseudocodes governing the TrustGuardAI framework.", font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    algo1_code = (
        "ALGORITHM 1: TrustGuardAI Multi-Signal Extraction and Sample Scoring\n"
        "Input: Potentially poisoned training corpus D_train = {(x_i, y_i)}_{i=1}^N\n"
        "       Clean validation split D_val = {(x_j, y_j)}_{j=1}^{N_val}\n"
        "       Pre-trained Transformer encoder phi, Zero-shot classifier head h_theta\n"
        "       Neighborhood size k, Perturbation count M, Perturbation variance scale sigma_p\n"
        "Output: Sample-level anomaly score vectors S in R^{N x 4}\n"
        "\n"
        "1.  // Step 1: Pre-compute Class Centroids from Clean Validation Split\n"
        "2.  For each class c in {1, ..., C}:\n"
        "3.      D_val^c = {(x, y) in D_val | y == c}\n"
        "4.      mu_c = (1 / |D_val^c|) * sum_{(x_j, y_j) in D_val^c} phi(x_j)\n"
        "5.  End For\n"
        "\n"
        "6.  // Step 2: Build Global Representation Index\n"
        "7.  Z_train = [phi(x_1), phi(x_2), ..., phi(x_N)] in R^{N x d}\n"
        "8.  Build k-d tree or FAISS index T_index over Z_train\n"
        "\n"
        "9.  // Step 3: Compute Signals for each training candidate (x_i, y_i)\n"
        "10. For i = 1 to N:\n"
        "11.     z_i = Z_train[i]\n"
        "12.     // Signal 1: Class-Aware Semantic Centroid Distance\n"
        "13.     S_semantic[i] = 1.0 - (dot(z_i, mu_{y_i})) / (norm(z_i) * norm(mu_{y_i}))\n"
        "\n"
        "14.     // Signal 2: Local Neighborhood Label Discordance\n"
        "15.     N_k(z_i) = Query(T_index, z_i, k)\n"
        "16.     p_i(c) = (1 / k) * sum_{j in N_k(z_i)} I(y_j == c),  for c = 1..C\n"
        "17.     H(p_i) = -sum_{c=1}^C p_i(c) * log(p_i(c) + 1e-9)\n"
        "18.     S_knn[i] = -log(p_i(y_i) + 1e-9) + lambda_e * H(p_i)\n"
        "\n"
        "19.     // Signal 3: Perturbation Prediction Stability\n"
        "20.     Generate M masked perturbations {x_i^(1), ..., x_i^(M)} using P_m\n"
        "21.     v_i = (1 / M) * sum_{m=1}^M norm(h_theta(phi(x_i^(m))) - h_theta(z_i))^2\n"
        "22.     S_perturb[i] = exp(-v_i / (sigma_p^2))\n"
        "\n"
        "23.     // Signal 4: Local Outlier Factor (LOF) Density\n"
        "24.     lrd_i = |N_k(z_i)| / sum_{o in N_k(z_i)} max(dist_k(o), dist(z_i, o))\n"
        "25.     S_density[i] = (1 / |N_k(z_i)|) * sum_{o in N_k(z_i)} (lrd_o / lrd_i)\n"
        "26. End For\n"
        "27. Return S = [S_semantic, S_knn, S_perturb, S_density]\n"
    )
    p_a1 = add_paragraph(doc, algo1_code, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=14, line_spacing=1.15)
    p_a1.paragraph_format.left_indent = Inches(0.2)

    algo2_code = (
        "ALGORITHM 2: Validation-Quantile Threshold Calibration and Dataset Purification\n"
        "Input: Raw training signal matrix S_train in R^{N x 4}\n"
        "       Validation signal matrix S_val in R^{N_val x 4}\n"
        "       Signal fusion weights w = [w_1, w_2, w_3, w_4], sum(w) = 1.0\n"
        "       False-positive budget on benign validation data alpha_fp (e.g., 0.02)\n"
        "Output: Purified training dataset D_purified, Quarantined audit log D_quarantine\n"
        "\n"
        "1.  // Step 1: Compute Quantile MinMax Bounds on Clean Validation Data\n"
        "2.  For k = 1 to 4:\n"
        "3.      q_{0.01}^k = Quantile_{0.01} ({S_val[j, k] | j = 1..N_val})\n"
        "4.      q_{0.99}^k = Quantile_{0.99} ({S_val[j, k] | j = 1..N_val})\n"
        "5.  End For\n"
        "\n"
        "6.  // Step 2: Normalize Validation and Training Signals\n"
        "7.  For each sample j in D_val:\n"
        "8.      S_val_norm[j, k] = clip((S_val[j, k] - q_{0.01}^k) / (q_{0.99}^k - q_{0.01}^k + 1e-9), 0, 1)\n"
        "9.      S_val_composite[j] = sum_{k=1}^4 w_k * S_val_norm[j, k]\n"
        "10. End For\n"
        "\n"
        "11. For each sample i in D_train:\n"
        "12.     S_train_norm[i, k] = clip((S_train[i, k] - q_{0.01}^k) / (q_{0.99}^k - q_{0.01}^k + 1e-9), 0, 1)\n"
        "13.     S_train_composite[i] = sum_{k=1}^4 w_k * S_train_norm[i, k]\n"
        "14. End For\n"
        "\n"
        "15. // Step 3: Calibrate Decision Threshold on Validation Distribution\n"
        "16. tau* = Quantile_{1 - alpha_fp} ({S_val_composite[j] | j = 1..N_val})\n"
        "\n"
        "17. // Step 4: Execute Purification and Quarantine Partitioning\n"
        "18. D_purified = {}\n"
        "19. D_quarantine = {}\n"
        "20. For i = 1 to N:\n"
        "21.     If S_train_composite[i] >= tau*:\n"
        "22.         D_quarantine = D_quarantine U {(x_i, y_i, S_train_composite[i], S_train_norm[i])}\n"
        "23.     Else:\n"
        "24.         D_purified = D_purified U {(x_i, y_i)}\n"
        "25.     End If\n"
        "26. End For\n"
        "27. Return D_purified, D_quarantine\n"
    )
    p_a2 = add_paragraph(doc, algo2_code, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=14, line_spacing=1.15)
    p_a2.paragraph_format.left_indent = Inches(0.2)

    doc.add_page_break()

    # ========================== APPENDIX B ==========================
    add_heading_1(doc, "APPENDIX B: ENGINEERING DATA SCHEMAS & API CONTRACTS")
    add_paragraph(doc, "This appendix defines the formal JSON Schema contracts for system interoperability and MLOps audit trails.", font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10, line_spacing=1.5)

    schema_text = (
        "// 1. Canonical Ingestion Sample Schema (JSON Schema v7)\n"
        "{\n"
        "  \"$schema\": \"http://json-schema.org/draft-07/schema#\",\n"
        "  \"title\": \"CanonicalSample\",\n"
        "  \"type\": \"object\",\n"
        "  \"required\": [\"sample_id\", \"text\", \"label\", \"split\"],\n"
        "  \"properties\": {\n"
        "    \"sample_id\": {\"type\": \"string\", \"pattern\": \"^[a-zA-Z0-9_-]{8,64}$\"},\n"
        "    \"text\": {\"type\": \"string\", \"minLength\": 1, \"maxLength\": 10000},\n"
        "    \"label\": {\"type\": \"integer\", \"minimum\": 0},\n"
        "    \"split\": {\"type\": \"string\", \"enum\": [\"train\", \"val\", \"test\"]},\n"
        "    \"poison_ground_truth\": {\"type\": [\"boolean\", \"null\"]},\n"
        "    \"metadata\": {\"type\": \"object\"}\n"
        "  }\n"
        "}\n\n"
        "// 2. Quarantine Audit Log Record Schema\n"
        "{\n"
        "  \"title\": \"QuarantineRecord\",\n"
        "  \"type\": \"object\",\n"
        "  \"required\": [\"sample_id\", \"composite_score\", \"threshold\", \"signal_breakdown\", \"decision\"],\n"
        "  \"properties\": {\n"
        "    \"sample_id\": {\"type\": \"string\"},\n"
        "    \"composite_score\": {\"type\": \"number\", \"minimum\": 0.0, \"maximum\": 1.0},\n"
        "    \"threshold\": {\"type\": \"number\"},\n"
        "    \"decision\": {\"type\": \"string\", \"enum\": [\"QUARANTINE\", \"ACCEPT\"]},\n"
        "    \"signal_breakdown\": {\n"
        "      \"type\": \"object\",\n"
        "      \"properties\": {\n"
        "        \"semantic_centroid_score\": {\"type\": \"number\"},\n"
        "        \"knn_discordance_score\": {\"type\": \"number\"},\n"
        "        \"perturbation_stability_score\": {\"type\": \"number\"},\n"
        "        \"density_lof_score\": {\"type\": \"number\"}\n"
        "      }\n"
        "    }\n"
        "  }\n"
        "}\n"
    )
    p_sch = add_paragraph(doc, schema_text, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=14, line_spacing=1.15)
    p_sch.paragraph_format.left_indent = Inches(0.2)

    # Save output document
    output_docx_path = r"C:\Users\Abish Barnodia\OneDrive\Desktop\society security\TrustGuardAI_Project_Phase1_Report.docx"
    doc.save(output_docx_path)
    print(f"Report generated successfully: {output_docx_path}")

if __name__ == "__main__":
    build_full_document()
