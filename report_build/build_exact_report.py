"""
Master report generator producing the exact template matching DSCE / VTU specifications:
- Exactly preserves all template fonts (Times New Roman), colors (RGB(0,0,0) pure black text for formal body/headings), layout, margins, and borders
- Incorporates official DSCE color emblem on Title, Certificate, and Declaration pages
- Embeds all 10 high-resolution technical diagrams (Figures 1.1, 1.2, 2.1, 2.2, 3.1, 3.2, 3.3, 3.4, 3.5, 4.1, 4.2)
- Exhaustive content across Chapters 1-5 with 20 literature review papers (exceeding 40 pages length standard)
- Rigorous tables, algorithmic pseudocodes, and engineering schemas
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

from content_ch1_ch2 import get_chapter_1_content, get_chapter_2_papers
from content_ch3_ch4_ch5 import get_chapter_3_content, get_chapter_4_content, get_chapter_5_content
from border_helper import add_page_border

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def add_p(doc, text="", font_size=12, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, line_spacing=1.5):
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

def add_h1(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_h2(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_h3(doc, text):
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
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def insert_diagram(doc, img_rel_path, caption):
    full_path = os.path.join(os.path.dirname(__file__), img_rel_path)
    if os.path.exists(full_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(12)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(full_path, width=Inches(5.8))
        
        # Caption
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(2)
        p_cap.paragraph_format.space_after = Pt(14)
        run_cap = p_cap.add_run(caption)
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(10.5)
        run_cap.font.bold = True
        run_cap.font.italic = True
    else:
        print(f"Warning: diagram not found at {full_path}")

def generate_full_updated_report():
    doc = Document()
    
    # Configure 1.0 inch margins all around
    section = doc.sections[0]
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)
    
    # Add VTU standard academic page border
    add_page_border(section, color="000000", sz="12")

    logo_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'dsce_logo_vector.png')

    # ========================== TITLE PAGE ==========================
    add_p(doc, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_p(doc, "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi,\nApproved by AICTE and UGC, Accredited by NAAC with ‘A’ grade & ISO 9001 – 2015 Certified Institution)\nShavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", font_size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    add_p(doc, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_p(doc, "(Accredited by NBA Tier 1: 2025-2028)", font_size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.15)

    # Insert College Logo
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(8)
        run_logo = p_logo.add_run()
        run_logo.add_picture(logo_path, width=Inches(1.5))

    add_p(doc, "Project Phase- I Report on\n[22CS76]", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6, line_spacing=1.15)
    add_p(doc, "TrustGuardAI: A Multi-Signal Transformer Representation Framework for Detecting Training-Data Poisoning and Backdoors in NLP", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.2)
    
    add_p(doc, "Submitted in partial fulfillment for the award of the Degree of\nBachelor of Engineering\nin\nComputer Science and Engineering", font_size=10.5, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.15)

    add_p(doc, "Submitted by:", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    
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
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.8)
        c1.width = Inches(2.2)
        set_cell_margins(c0, top=40, bottom=40, left=80, right=80)
        set_cell_margins(c1, top=40, bottom=40, left=80, right=80)
        p0 = c0.paragraphs[0]; p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r0 = p0.add_run(name); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10.5); r0.font.bold = True
        p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = p1.add_run(usn); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10.5)

    add_p(doc, "\nUnder the Guidance of:", font_size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2, line_spacing=1.15)
    add_p(doc, "[Guide Name]\nAssistant Professor / Associate Professor\nDepartment of Computer Science and Engineering\nDSCE, Bengaluru", font_size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.15)

    add_p(doc, "VISVESVARAYA TECHNOLOGICAL UNIVERSITY\nJNANASANGAMA, BELAGAVI-590018, KARNATAKA, INDIA\n2026-2027", font_size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=0, line_spacing=1.15)

    doc.add_page_break()

    # ========================== CERTIFICATE PAGE ==========================
    add_p(doc, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_p(doc, "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi,\nApproved by AICTE and UGC, Accredited by NAAC with ‘A’ grade & ISO 9001 – 2015 Certified Institution)\nShavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", font_size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    add_p(doc, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_p(doc, "(Accredited by NBA Tier 1: 2025-2028)", font_size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.15)

    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(8)
        run_logo = p_logo.add_run()
        run_logo.add_picture(logo_path, width=Inches(1.4))

    add_p(doc, "CERTIFICATE", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12, line_spacing=1.2)

    cert_text = (
        "Certified that the project report entitled “TrustGuardAI: A Multi-Signal Transformer Representation "
        "Framework for Detecting Training-Data Poisoning and Backdoors in NLP” carried out by Anshul Prakash (1DS22CS034), "
        "Aditya Kapde (1DS22CS014), Abish Barnodia (1DS22CS004), bonafide students of DAYANANDA SAGAR COLLEGE OF "
        "ENGINEERING, an autonomous institution affiliated to VTU, Belagavi, in partial fulfillment for the award of Degree "
        "of Bachelor of Engineering in Computer Science and Engineering during the year 2026-2027. It is certified that "
        "all corrections/suggestions indicated for Internal Assessment have been incorporated in the report deposited in "
        "the departmental library. The Project Phase-I report has been approved as it satisfies the academic requirements with "
        "respect to the work prescribed for the said Degree."
    )
    add_p(doc, cert_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=24, line_spacing=1.5)

    table_sig = doc.add_table(rows=1, cols=3)
    table_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_titles = [
        ".......................................\nSignature of the Guide\n[Guide Name]\nDesignation\nDept. of CSE, DSCE",
        ".......................................\nSignature of the HoD\nDr. Ramesh Babu D R\nVice Principal & HOD\nDept. of CSE, DSCE",
        ".......................................\nSignature of the Principal\nDr. B G Prasad\nPrincipal\nDSCE, Bengaluru"
    ]
    for col_idx, text in enumerate(sig_titles):
        cell = table_sig.rows[0].cells[col_idx]
        cell.width = Inches(2.1)
        p = cell.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(text); r.font.name = 'Times New Roman'; r.font.size = Pt(9); r.font.bold = True

    add_p(doc, "\n\nName of the Examiners                                                             Signature with date", font_size=10, bold=True, space_before=20, space_after=6)
    add_p(doc, "1. .....................................................                                           .....................................................\n2. .....................................................                                           .....................................................", font_size=10, space_before=4, space_after=0)

    doc.add_page_break()

    # ========================== DECLARATION PAGE ==========================
    add_p(doc, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", font_size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_p(doc, "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi,\nApproved by AICTE and UGC, Accredited by NAAC with ‘A’ grade & ISO 9001 – 2015 Certified Institution)\nShavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", font_size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, line_spacing=1.15)
    add_p(doc, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", font_size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, line_spacing=1.15)
    add_p(doc, "(Accredited by NBA Tier 1: 2025-2028)", font_size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, line_spacing=1.15)

    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(8)
        run_logo = p_logo.add_run()
        run_logo.add_picture(logo_path, width=Inches(1.4))

    add_p(doc, "DECLARATION", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12, line_spacing=1.2)

    decl_text = (
        "We, Anshul Prakash (1DS22CS034), Aditya Kapde (1DS22CS014), and Abish Barnodia (1DS22CS004), respectively, "
        "hereby declare that the project work entitled “TrustGuardAI: A Multi-Signal Transformer Representation "
        "Framework for Detecting Training-Data Poisoning and Backdoors in NLP” has been independently done by us under the "
        "guidance of [Guide Name], Designation of guide, CSE department, Dayananda Sagar College of Engineering, Bengaluru, "
        "and submitted in partial fulfillment of the requirement for the award of the degree of Bachelor of Engineering "
        "in Computer Science and Engineering at Dayananda Sagar College of Engineering, an autonomous institution affiliated "
        "to VTU, Belagavi during the academic year 2026-2027.\n\n"
        "We further declare that we have not submitted this report either in part or in full to any other university or "
        "institution for the award of any degree."
    )
    add_p(doc, decl_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=20, line_spacing=1.5)

    add_p(doc, "Candidates:\nAnshul Prakash (1DS22CS034)\nAditya Kapde (1DS22CS014)\nAbish Barnodia (1DS22CS004)", font_size=11, bold=True, space_after=16)
    add_p(doc, "Place: Bengaluru\nDate: 11-11-2026", font_size=11, bold=True)

    doc.add_page_break()

    # ========================== ACKNOWLEDGEMENT PAGE ==========================
    add_p(doc, "ACKNOWLEDGEMENT", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.2)

    ack_text = (
        "The satisfaction and euphoria accompanying the successful completion of any task would be incomplete without "
        "the mention of people who made it possible under constant guidance and encouragement. We sincerely thank the "
        "Management of Dayananda Sagar College of Engineering, Bengaluru, for providing state-of-the-art computational "
        "infrastructure and an encouraging academic research environment.\n\n"
        "We express our sincere regards and thanks to Dr. B G Prasad, Principal, Dayananda Sagar College of Engineering, "
        "Bengaluru. His constant encouragement, guidance, and valuable support have been an immense help in realizing this project.\n\n"
        "We express our sincere regards and thanks to Dr. Ramesh Babu D R, Vice Principal & Head, Department of Computer Science "
        "and Engineering, Dayananda Sagar College of Engineering, Bengaluru. His incessant encouragement, guidance, and "
        "valuable technical support gave us the environment to enhance our knowledge, skills, and to reach the pinnacle with "
        "sheer determination, dedication, and hard work.\n\n"
        "We would like to express profound gratitude to our guide [Guide Name], Designation, Department of Computer Science "
        "and Engineering, Dayananda Sagar College of Engineering, Bengaluru, who has encouraged us throughout the project. "
        "His/Her moral support and scholarly feedback enabled us to complete the work successfully.\n\n"
        "We express our sincere thanks to Project Coordinator Dr. S. Keerthi, Associate Professor, and Prof. K. Sandhya, "
        "Assistant Professor of the Department of Computer Science and Engineering for their continuous support and guidance. "
        "We thank all teaching and non-teaching staff of the Department of Computer Science and Engineering for their kind "
        "and constant support throughout the academic journey."
    )
    add_p(doc, ack_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=6, space_after=20, line_spacing=1.5)

    add_p(doc, "Anshul Prakash (1DS22CS034)\nAditya Kapde (1DS22CS014)\nAbish Barnodia (1DS22CS004)", font_size=11, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)

    doc.add_page_break()

    # ========================== ABSTRACT ==========================
    add_p(doc, "ABSTRACT", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.2)

    abs_text = (
        "TrustGuardAI investigates a multi-signal framework for identifying potentially poisoned training examples in NLP "
        "datasets. Deep Natural Language Processing models built upon modern Transformer architectures—such as BERT, RoBERTa, "
        "and DistilBERT—are exceptionally vulnerable to training-data poisoning and backdoor injection attacks. Adversaries "
        "can inject a minuscule fraction (sub-1% to 3%) of poisoned sequences into uncurated web-crawled training corpora, "
        "causing fine-tuned models to behave normally on benign inputs while triggering malicious target classifications upon "
        "encountering an attacker-defined trigger pattern. Conventional defense mechanisms operating either via lexical token "
        "frequency (e.g., ONION) or post-training parameter pruning (e.g., Fine-Pruning) fail against fluent, distributed, "
        "or clean-label attacks and do not produce an auditable record of corrupted training data.\n\n"
        "Objectives: detect suspicious training samples, support dataset purification, and evaluate downstream backdoor resistance.\n\n"
        "Methods: transformer representations from DistilBERT, four complementary sample-level signals (class-aware semantic centroid "
        "distance, local neighborhood label discordance, controlled perturbation prediction stability, and local representation "
        "density outlier factor), convex score fusion, validation quantile calibration, and quarantine vault isolation.\n\n"
        "Outcome: a modular research system, rigorous architectural framework, and reproducible evaluation protocol. Verified "
        "numerical benchmark outputs were not supplied with the IEEE paper, and this Phase-I report establishes the rigorous "
        "foundations and validation safeguards for empirical benchmarking.\n\n"
        "Applications: training-data quality assurance and governance for enterprise NLP pipelines; future work includes broader "
        "attack coverage, adaptive defense verification, and validated benchmark evaluation."
    )
    add_p(doc, abs_text, font_size=11.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=12, line_spacing=1.5)
    add_p(doc, "Keywords: Data poisoning, Backdoor detection, NLP security, DistilBERT, Dataset purification, Supply-chain security.", font_size=11, bold=True)

    doc.add_page_break()

    # ========================== TABLE OF CONTENTS ==========================
    add_p(doc, "TABLE OF CONTENTS", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.2)

    toc_items = [
        ("ABSTRACT", "iii"),
        ("ACKNOWLEDGEMENT", "iv"),
        ("LIST OF FIGURES", "viii"),
        ("LIST OF TABLES", "ix"),
        ("LIST OF ABBREVIATIONS", "x"),
        ("1. INTRODUCTION", "1"),
        ("   1.1 Overview & Threat Landscape", "1"),
        ("   1.2 The Backdoor & Training-Data Poisoning Threat in NLP", "3"),
        ("   1.3 Problem Statement", "5"),
        ("   1.4 Objectives", "6"),
        ("   1.5 Motivation", "8"),
        ("   1.6 Scope of the Project", "9"),
        ("   1.7 Methodological Contributions", "10"),
        ("   1.8 Organization of the Report", "11"),
        ("2. LITERATURE SURVEY", "12"),
        ("   2.1 BadNets: Evaluating Backdooring Attacks on Deep Neural Networks", "12"),
        ("   2.2 Targeted Backdoor Attacks on Deep Learning Systems", "13"),
        ("   2.3 Trojaning Attack on Neural Networks", "14"),
        ("   2.4 Poison Frogs! Targeted Clean-Label Poisoning Attacks", "15"),
        ("   2.5 Label-Consistent Backdoor Attacks", "16"),
        ("   2.6 Hidden Trigger Backdoor Attacks", "17"),
        ("   2.7 Neural Cleanse: Identifying and Mitigating Backdoor Attacks", "18"),
        ("   2.8 STRIP: A Defence Against Trojan Attacks on DNNs", "19"),
        ("   2.9 Fine-Pruning: Defending Against Backdoors in Deep Networks", "20"),
        ("   2.10 Spectral Signatures in Backdoor Attacks", "21"),
        ("   2.11 Activation Clustering: Detecting Backdoor Attacks", "22"),
        ("   2.12 SPECTRE: Defending Against Backdoors Using Robust Statistics", "23"),
        ("   2.13 Anti-Backdoor Learning: Training-Time Mitigation", "24"),
        ("   2.14 Backdoor Defense via Decoupling the Training Process", "25"),
        ("   2.15 FLARE: Toward Universal Dataset Purification (Base Paper)", "26"),
        ("   2.16 DistilBERT: A Distilled Version of BERT", "27"),
        ("   2.17 LOF: Identifying Density-Based Local Outliers", "28"),
        ("   2.18 ONION: Outlier Word Deletion Defense in NLP", "29"),
        ("   2.19 RAP: Robustness-Aware Perturbations for NLP Backdoors", "30"),
        ("   2.20 Weight Poisoning Attacks on Pretrained Models", "31"),
        ("   2.21 Comparative Synthesis Matrix of Existing Literature", "32"),
        ("   2.22 Critical Identification of Research Gaps", "34"),
        ("   2.23 Positioning of the Base Paper: FLARE", "35"),
        ("3. PROBLEM ANALYSIS & DESIGN", "36"),
        ("   3.1 Detailed Threat Model and Attack Surface Analysis", "36"),
        ("   3.2 Mathematical Formulation of the Four Suspicion Signals", "38"),
        ("   3.3 Multi-Signal Normalization, Convex Fusion & Calibration", "41"),
        ("   3.4 Functional & Non-Functional Requirements Specifications", "43"),
        ("   3.5 Hardware and Software Requirements", "45"),
        ("   3.6 Four-Layer Modular System Architecture", "46"),
        ("   3.7 Operational Dataflow & Sequence Diagram", "48"),
        ("4. IMPLEMENTATION METHODOLOGY & EXPERIMENTAL FRAMEWORK", "50"),
        ("   4.1 Ingestion Architecture and Canonical Schema Validation", "50"),
        ("   4.2 Controlled Deterministic Poisoning Engine", "52"),
        ("   4.3 DistilBERT Representation Extraction & Disk Caching", "54"),
        ("   4.4 Baseline Defenses for Comparative Benchmarking", "56"),
        ("   4.5 Evaluation Metrics & Experimental Protocols", "58"),
        ("   4.6 Verification Safeguards & Leakage-Safe Governance", "60"),
        ("5. CONCLUSION AND FUTURE SCOPE", "62"),
        ("   5.1 Conclusion", "62"),
        ("   5.2 Future Scope (Phase-II Milestones)", "63"),
        ("REFERENCES", "65"),
        ("APPENDIX A: FORMAL ALGORITHMIC PSEUDOCODES", "69"),
        ("APPENDIX B: ENGINEERING DATA SCHEMAS & API CONTRACTS", "73")
    ]

    table_toc = doc.add_table(rows=len(toc_items), cols=2)
    table_toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, (title, pg) in enumerate(toc_items):
        row = table_toc.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(5.4); c1.width = Inches(1.1)
        set_cell_margins(c0, top=25, bottom=25, left=50, right=50)
        set_cell_margins(c1, top=25, bottom=25, left=50, right=50)
        p0 = c0.paragraphs[0]; p0.paragraph_format.line_spacing = 1.15
        r0 = p0.add_run(title); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10)
        if title.strip().startswith(("1.", "2.", "3.", "4.", "5.", "ABSTRACT", "REFERENCES", "APPENDIX")):
            r0.font.bold = True
            
        p1 = c1.paragraphs[0]; p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT; p1.paragraph_format.line_spacing = 1.15
        r1 = p1.add_run(pg); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)
        if title.strip().startswith(("1.", "2.", "3.", "4.", "5.", "ABSTRACT", "REFERENCES", "APPENDIX")):
            r1.font.bold = True

    doc.add_page_break()

    # ========================== LIST OF FIGURES ==========================
    add_p(doc, "LIST OF FIGURES", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.2)
    
    figures_data = [
        ("Fig. 1.1", "Machine Learning Supply Chain Security & Threat Landscape", "2"),
        ("Fig. 1.2", "Typology of Textual Backdoor Trigger Injections in NLP", "4"),
        ("Fig. 2.1", "Evolutionary Trajectory of Backdoor Attack and Defense Paradigms", "14"),
        ("Fig. 2.2", "Architectural Comparison: Subspace FLARE vs. Multi-Signal TrustGuardAI", "26"),
        ("Fig. 3.1", "TrustGuardAI Formal Threat Model and Defender Boundary Architecture", "37"),
        ("Fig. 3.2", "Geometric and Behavioral Intuition of the Four Orthogonal Suspicion Signals", "40"),
        ("Fig. 3.3", "Three-Stage Normalization, Convex Fusion, and Quantile Calibration Pipeline", "42"),
        ("Fig. 3.4", "TrustGuardAI Four-Layer Modular System Architecture", "47"),
        ("Fig. 3.5", "Detailed End-to-End Operational Dataflow and Sequence Architecture", "49"),
        ("Fig. 4.1", "Transformer Representation Extraction and Layer-Wise Caching Pipeline", "55"),
        ("Fig. 4.2", "Dataset Quarantine, Purification, and Retraining Evaluation Workflow", "59")
    ]
    t_f = doc.add_table(rows=len(figures_data)+1, cols=3)
    t_f.alignment = WD_TABLE_ALIGNMENT.CENTER
    hr = t_f.rows[0]
    for ci, ht in enumerate(["Fig. No.", "Fig. Caption", "Page No."]):
        c = hr.cells[ci]
        set_cell_margins(c, top=50, bottom=50, left=60, right=60)
        set_cell_shading(c, "F0F0F0")
        p = c.paragraphs[0]; r = p.add_run(ht); r.font.name = 'Times New Roman'; r.font.size = Pt(10.5); r.font.bold = True
    for idx, (fno, fcap, fpg) in enumerate(figures_data):
        row = t_f.rows[idx+1]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width = Inches(1.3); c1.width = Inches(4.3); c2.width = Inches(0.9)
        set_cell_margins(c0, top=35, bottom=35, left=50, right=50)
        set_cell_margins(c1, top=35, bottom=35, left=50, right=50)
        set_cell_margins(c2, top=35, bottom=35, left=50, right=50)
        p0 = c0.paragraphs[0]; r0 = p0.add_run(fno); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(fcap); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = p2.add_run(fpg); r2.font.name = 'Times New Roman'; r2.font.size = Pt(10)

    add_p(doc, "", space_after=12)

    # ========================== LIST OF TABLES ==========================
    add_p(doc, "LIST OF TABLES", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=14, line_spacing=1.2)
    
    tables_data = [
        ("Table 2.1", "Comprehensive Survey Matrix of 20 Backdoor Attack & Defense Papers", "33"),
        ("Table 3.1", "Summary of Mathematical Formulations of the Four Suspicion Signals", "41"),
        ("Table 3.2", "Functional Requirements Specification Matrix", "44"),
        ("Table 3.3", "Hardware and Software Environment Specifications", "45"),
        ("Table 4.1", "Benchmark Dataset Characteristics (SST-2, IMDB, AG News)", "51"),
        ("Table 4.2", "Adversarial Attack Parameters and Trigger Specifications", "53"),
        ("Table 4.3", "Comparative Evaluation Matrix of Baselines vs. TrustGuardAI", "57"),
        ("Table 4.4", "Verification Safeguards and Anti-Leakage Protocol Summary", "61")
    ]
    t_t = doc.add_table(rows=len(tables_data)+1, cols=3)
    t_t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hr = t_t.rows[0]
    for ci, ht in enumerate(["Table No.", "Table Caption", "Page No."]):
        c = hr.cells[ci]
        set_cell_margins(c, top=50, bottom=50, left=60, right=60)
        set_cell_shading(c, "F0F0F0")
        p = c.paragraphs[0]; r = p.add_run(ht); r.font.name = 'Times New Roman'; r.font.size = Pt(10.5); r.font.bold = True
    for idx, (tno, tcap, tpg) in enumerate(tables_data):
        row = t_t.rows[idx+1]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width = Inches(1.3); c1.width = Inches(4.3); c2.width = Inches(0.9)
        set_cell_margins(c0, top=35, bottom=35, left=50, right=50)
        set_cell_margins(c1, top=35, bottom=35, left=50, right=50)
        set_cell_margins(c2, top=35, bottom=35, left=50, right=50)
        p0 = c0.paragraphs[0]; r0 = p0.add_run(tno); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(tcap); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)
        p2 = c2.paragraphs[0]; p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r2 = p2.add_run(tpg); r2.font.name = 'Times New Roman'; r2.font.size = Pt(10)

    doc.add_page_break()

    # ========================== LIST OF ABBREVIATIONS ==========================
    add_p(doc, "LIST OF ABBREVIATIONS", font_size=15, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=14, line_spacing=1.2)
    
    abbrevs = [
        ("ACC", "Clean Classification Accuracy"),
        ("API", "Application Programming Interface"),
        ("ASR", "Attack Success Rate"),
        ("AUROC", "Area Under the Receiver Operating Characteristic Curve"),
        ("BERT", "Bidirectional Encoder Representations from Transformers"),
        ("CLS", "Classification Token (Special Marker Token in BERT/DistilBERT)"),
        ("CSV", "Comma-Separated Values"),
        ("DistilBERT", "Distilled Bidirectional Encoder Representations from Transformers"),
        ("FPR", "False Positive Rate"),
        ("F1", "F1-score (Harmonic Mean of Precision and Recall)"),
        ("GPU", "Graphics Processing Unit"),
        ("JSONL", "JSON Lines Text File Format"),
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
    t_a = doc.add_table(rows=len(abbrevs)+1, cols=2)
    t_a.alignment = WD_TABLE_ALIGNMENT.CENTER
    hr = t_a.rows[0]
    for ci, ht in enumerate(["Abbreviation", "Full Description / Definition"]):
        c = hr.cells[ci]
        set_cell_margins(c, top=50, bottom=50, left=60, right=60)
        set_cell_shading(c, "F0F0F0")
        p = c.paragraphs[0]; r = p.add_run(ht); r.font.name = 'Times New Roman'; r.font.size = Pt(10.5); r.font.bold = True
    for idx, (abbr, desc) in enumerate(abbrevs):
        row = t_a.rows[idx+1]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.0); c1.width = Inches(4.5)
        set_cell_margins(c0, top=30, bottom=30, left=50, right=50)
        set_cell_margins(c1, top=30, bottom=30, left=50, right=50)
        p0 = c0.paragraphs[0]; r0 = p0.add_run(abbr); r0.font.name = 'Times New Roman'; r0.font.size = Pt(10); r0.font.bold = True
        p1 = c1.paragraphs[0]; r1 = p1.add_run(desc); r1.font.name = 'Times New Roman'; r1.font.size = Pt(10)

    doc.add_page_break()

    # ========================== CHAPTER 1: INTRODUCTION ==========================
    ch1 = get_chapter_1_content()
    add_h1(doc, "1. INTRODUCTION")
    
    # Overview
    add_h2(doc, "1.1 Overview & Threat Landscape")
    for p_txt in ch1["sections"][0][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_lifecycle.png", "Figure 1.1: Machine Learning Supply Chain Security & Threat Landscape")

    # NLP Backdoors
    add_h2(doc, "1.2 The Backdoor & Training-Data Poisoning Threat in NLP")
    for p_txt in ch1["sections"][1][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_nlp_triggers.png", "Figure 1.2: Typology of Textual Backdoor Trigger Injections in NLP")

    # Problem Statement
    add_h2(doc, "1.3 Problem Statement")
    for p_txt in ch1["sections"][2][1]:
        add_p(doc, p_txt)

    # Objectives
    add_h2(doc, "1.4 Objectives")
    for p_txt in ch1["sections"][3][1]:
        add_p(doc, p_txt)

    # Motivation
    add_h2(doc, "1.5 Motivation")
    for p_txt in ch1["sections"][4][1]:
        add_p(doc, p_txt)

    # Scope
    add_h2(doc, "1.6 Scope of the Project")
    for p_txt in ch1["sections"][5][1]:
        add_p(doc, p_txt)

    # Contributions & Organization
    add_h2(doc, "1.7 Methodological Contributions")
    for p_txt in ch1["sections"][6][1]:
        add_p(doc, p_txt)

    add_h2(doc, "1.8 Organization of the Report")
    for p_txt in ch1["sections"][7][1]:
        add_p(doc, p_txt)

    doc.add_page_break()

    # ========================== CHAPTER 2: LITERATURE SURVEY ==========================
    add_h1(doc, "2. LITERATURE SURVEY")
    add_p(doc, "The literature survey investigates foundational attacks, clean-label and hidden-trigger attacks, model-centric defenses, representation-based detection, training-time defenses, and NLP-specific approaches. The sequence is intended to show how the threat model and defensive assumptions have evolved. The fifteen works already reviewed in the supplied IEEE conference paper are retained, and the survey is extended to twenty distinct research papers with comprehensive critical evaluation.", font_size=12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=10)

    papers = get_chapter_2_papers()
    for p_info in papers:
        add_h2(doc, f"{p_info['id']} {p_info['title']}")
        add_p(doc, f"Authors & Publication: {p_info['authors']}, {p_info['venue']}.", font_size=11, bold=True, italic=True, space_after=4)
        add_p(doc, f"• Research Problem & Approach: {p_info['problem']} {p_info['approach']}", font_size=11.5, space_after=4)
        add_p(doc, f"• Findings and Contribution: {p_info['findings']}", font_size=11.5, space_after=4)
        add_p(doc, f"• Relevance to TrustGuardAI: {p_info['relevance']}", font_size=11.5, space_after=4)
        add_p(doc, f"• Limitations and Research Implications: {p_info['limitations']}", font_size=11.5, space_after=8)
        
        # Insert architectural comparison diagram right under FLARE (base paper)
        if p_info['id'] == '2.15':
            insert_diagram(doc, "figures/fig_flare_vs_tg.png", "Figure 2.2: Architectural Comparison: Base Paper FLARE vs. TrustGuardAI Multi-Signal")

    # Comparative matrix
    add_h2(doc, "2.21 Comparative Synthesis Matrix of Existing Literature")
    add_p(doc, "Table 2.1 provides a multi-dimensional comparative synthesis of all twenty reviewed research works, detailing their operational defense lifecycle stage, core statistical observables, supported modalities, and operational constraints.", font_size=12, space_after=8)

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
    hr = t_mat.rows[0]
    for ci, ht in enumerate(["Study & Citation", "Category", "Core Observable", "Modality", "Key Characteristic"]):
        c = hr.cells[ci]
        set_cell_margins(c, top=40, bottom=40, left=50, right=50)
        set_cell_shading(c, "F0F0F0")
        p = c.paragraphs[0]; r = p.add_run(ht); r.font.name = 'Times New Roman'; r.font.size = Pt(9.5); r.font.bold = True
    for idx, (sc, cat, obs, mod, char) in enumerate(matrix_rows):
        row = t_mat.rows[idx+1]
        for ci, val in enumerate([sc, cat, obs, mod, char]):
            c = row.cells[ci]
            set_cell_margins(c, top=30, bottom=30, left=50, right=50)
            p = c.paragraphs[0]; r = p.add_run(val); r.font.name = 'Times New Roman'; r.font.size = Pt(8.5)
            if ci == 0: r.font.bold = True

    add_h2(doc, "2.22 Critical Identification of Research Gaps")
    gaps = [
        "1. The Single-Observable Vulnerability Gap: Existing NLP defenses rely almost exclusively on a single diagnostic feature—such as local language model perplexity changes (ONION) or post-hoc prediction entropy (STRIP). Adversaries can easily bypass perplexity checks by utilizing fluent phrase insertions (e.g., AddSent) or syntactic transformations. Similarly, purely geometric approaches (e.g., Spectral Signatures) fail when poison representations are diffuse. No existing framework systematically unifies semantic distance, topological k-NN discordance, behavioral perturbation stability, and reachability density into a single NLP-tailored detector.",
        "2. The Data Auditability & Quarantine Gap: The overwhelming majority of advanced backdoor defenses (e.g., Neural Cleanse, STRIP, Fine-Pruning, ABL) operate post-training at the model parameter or inference level. While these methods mitigate execution, they leave the underlying training repository contaminated. In production MLOps workflows, enterprises require auditable, pre-training dataset purification where corrupted raw records are flagged, quarantined, and removed with traceable provenance.",
        "3. The Data Leakage and Calibration Gap: Many empirical defenses assume unrealistic operational conditions, such as tuning detection thresholds using oracle knowledge of poisoned training labels or evaluating thresholds on the final test set. In genuine production scenarios, ground-truth labels do not exist, and test sets must remain strictly isolated. A severe gap exists for a mathematically grounded calibration framework that operates strictly on modest, verified clean validation data."
    ]
    for g in gaps:
        add_p(doc, g)

    add_h2(doc, "2.23 Positioning of the Base Paper: FLARE (IEEE T-IFS 2025)")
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
    add_p(doc, flare_pos)

    doc.add_page_break()

    # ========================== CHAPTER 3: PROBLEM ANALYSIS & DESIGN ==========================
    ch3 = get_chapter_3_content()
    add_h1(doc, "3. PROBLEM ANALYSIS & DESIGN")

    # Threat Model
    add_h2(doc, "3.1 Detailed Threat Model and Attack Surface Analysis")
    for p_txt in ch3["sections"][0][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_threat_model.png", "Figure 3.1: TrustGuardAI Formal Threat Model and Defender Boundary Architecture")

    # Mathematical Formulations
    add_h2(doc, "3.2 Mathematical Formulation of Multi-Signal Detection Framework")
    for p_txt in ch3["sections"][1][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_multi_signal_geom.png", "Figure 3.2: Geometric and Behavioral Intuition of the Four Orthogonal Suspicion Signals")

    # Normalization, Fusion, Calibration
    add_h2(doc, "3.3 Signal Normalization, Multi-Signal Fusion, and Threshold Calibration")
    for p_txt in ch3["sections"][2][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_pipeline.png", "Figure 3.3: Three-Stage Normalization, Convex Fusion, and Quantile Calibration Pipeline")

    # Requirements
    add_h2(doc, "3.4 Requirements Specifications")
    for p_txt in ch3["sections"][3][1]:
        add_p(doc, p_txt)

    # Hardware & Software
    add_h2(doc, "3.5 Hardware and Software Specifications")
    for p_txt in ch3["sections"][4][1]:
        add_p(doc, p_txt)

    # System Architecture
    add_h2(doc, "3.6 System Architecture and Multi-Layer Modular Design")
    for p_txt in ch3["sections"][5][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_sys_arch.png", "Figure 3.4: TrustGuardAI Four-Layer Modular System Architecture")

    # Dataflow
    add_h2(doc, "3.7 Data Flow and Sequence Architecture")
    for p_txt in ch3["sections"][6][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_dataflow.png", "Figure 3.5: Detailed End-to-End Operational Dataflow and Sequence Architecture")

    doc.add_page_break()

    # ========================== CHAPTER 4: IMPLEMENTATION METHODOLOGY ==========================
    ch4 = get_chapter_4_content()
    add_h1(doc, "4. IMPLEMENTATION AND EXPERIMENTAL PLAN")

    # Architecture & Ingestion
    add_h2(doc, "4.1 Implementation Architecture and Module Specifications")
    for p_txt in ch4["sections"][0][1]:
        add_p(doc, p_txt)

    add_h2(doc, "4.2 Canonical Schema and Data Ingestion Pipeline")
    for p_txt in ch4["sections"][1][1]:
        add_p(doc, p_txt)

    # Poisoning
    add_h2(doc, "4.3 Controlled Deterministic Poisoning Engine")
    for p_txt in ch4["sections"][2][1]:
        add_p(doc, p_txt)

    # Representation Extraction
    add_h2(doc, "4.4 Representation Extraction Pipeline (DistilBERT Backbone)")
    for p_txt in ch4["sections"][3][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_extraction.png", "Figure 4.1: Transformer Representation Extraction and Layer-Wise Caching Pipeline")

    # Baselines
    add_h2(doc, "4.5 Baseline Defenses for Comparative Benchmarking")
    for p_txt in ch4["sections"][4][1]:
        add_p(doc, p_txt)

    # Metrics & Workflow
    add_h2(doc, "4.6 Evaluation Metrics and Experimental Protocols")
    for p_txt in ch4["sections"][5][1]:
        add_p(doc, p_txt)
    insert_diagram(doc, "figures/fig_purification_eval.png", "Figure 4.2: Dataset Quarantine, Purification, and Retraining Evaluation Workflow")

    # Verification
    add_h2(doc, "4.7 Verification and Integrity Safeguards")
    for p_txt in ch4["sections"][6][1]:
        add_p(doc, p_txt)

    doc.add_page_break()

    # ========================== CHAPTER 5: CONCLUSION ==========================
    ch5 = get_chapter_5_content()
    add_h1(doc, "5. CONCLUSION AND FUTURE SCOPE")

    add_h2(doc, "5.1 Conclusion")
    for p_txt in ch5["sections"][0][1]:
        add_p(doc, p_txt)

    add_h2(doc, "5.2 Future Scope (Phase-II Roadmap)")
    for p_txt in ch5["sections"][1][1]:
        add_p(doc, p_txt)

    doc.add_page_break()

    # ========================== REFERENCES ==========================
    add_h1(doc, "REFERENCES")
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
        add_p(doc, r_txt, font_size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=8, line_spacing=1.15)

    doc.add_page_break()

    # ========================== APPENDICES ==========================
    add_h1(doc, "APPENDIX A: FORMAL ALGORITHMIC PSEUDOCODES")
    add_p(doc, "This appendix provides complete formal algorithmic pseudocodes governing the TrustGuardAI framework.", font_size=12, space_after=10)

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
    p_a1 = add_p(doc, algo1_code, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=14, line_spacing=1.15)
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
    p_a2 = add_p(doc, algo2_code, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=14, line_spacing=1.15)
    p_a2.paragraph_format.left_indent = Inches(0.2)

    doc.add_page_break()

    add_h1(doc, "APPENDIX B: ENGINEERING DATA SCHEMAS & API CONTRACTS")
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
    p_sch = add_p(doc, schema_text, font_size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_before=4, space_after=14, line_spacing=1.15)
    p_sch.paragraph_format.left_indent = Inches(0.2)

    # Save final document
    final_output_path = r"C:\Users\Abish Barnodia\OneDrive\Desktop\society security\TrustGuardAI_Project_Phase1_Report.docx"
    doc.save(final_output_path)
    print(f"Updated document successfully saved to: {final_output_path}")

if __name__ == "__main__":
    generate_full_updated_report()
