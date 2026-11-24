"""
Build the final report by cloning the uploaded template .docx and injecting
the full TrustGuardAI content into it, preserving:
  - The EXACT page borders (thinThickSmallGap/thickThinSmallGap, sz=24, color=auto)
  - The EXACT logos (image_1.jpeg = DSCE crest, image_2.jpeg = VTU crest, etc.)
  - The EXACT font sizes (EMU values):
      Title header: 17pt (215900 EMU)
      Affiliation lines: 10pt (127000 EMU)
      Address line: 12pt (152400 EMU)
      Dept: 14pt (177800 EMU)
      Subcode/title: 16pt (203200 EMU)
      Body text: 12pt (152400 EMU)
      Heading 1: 18pt (228600 EMU)
      Heading 2: 14pt (177800 EMU)
  - Color: ALL black (000000), no colored headings
  - Section 0 margins: top=0.50, bottom=0.94, left=0.75, right=0.81
  - Section 1+ margins: 1.0 inch all
  - Certificate body: 12pt, JUSTIFY, line-spacing 2.0
  - Default style: Times New Roman, 12pt, black

Strategy: Open the template as the base, clear body content after the front-matter,
then programmatically append all chapters. This keeps the XML structure, borders, logos,
styles, and embedded images intact.
"""

import os
import sys
import copy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from docx import Document
from docx.shared import Inches, Pt, Emu, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

from content_ch1_ch2 import get_chapter_1_content, get_chapter_2_papers
from content_ch3_ch4_ch5 import get_chapter_3_content, get_chapter_4_content, get_chapter_5_content

TEMPLATE_PATH = r"C:\Users\Abish Barnodia\.gemini\antigravity\brain\84cb096e-2952-4271-bbc8-0acfcf962d35\.user_uploaded\media_1794335930527_37a284d1.docx"
OUTPUT_PATH = r"C:\Users\Abish Barnodia\OneDrive\Desktop\society security\TrustGuardAI_Project_Phase1_Report.docx"
FIGURES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figures')

# EMU constants matching the template exactly
EMU_17PT = 215900
EMU_16PT = 203200
EMU_14PT = 177800
EMU_12PT = 152400
EMU_10PT = 127000
BLACK = RGBColor(0, 0, 0)

def add_run(para, text, size_emu=EMU_12PT, bold=False, italic=False, underline=False, font_name='Times New Roman'):
    """Add a run with exact EMU sizing to match template."""
    run = para.add_run(text)
    run.font.name = font_name
    run.font.size = size_emu
    run.font.bold = bold
    run.font.italic = italic
    run.font.underline = underline
    run.font.color.rgb = BLACK
    return run

def add_body_para(doc, text, size_emu=EMU_12PT, bold=False, italic=False,
                  align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5,
                  space_after=None, space_before=None):
    """Add a body paragraph matching the template's 'Default' style."""
    p = doc.add_paragraph()
    p.style = doc.styles['Default']
    p.alignment = align
    if line_spacing:
        p.paragraph_format.line_spacing = line_spacing
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    if text:
        add_run(p, text, size_emu=size_emu, bold=bold, italic=italic)
    return p

def add_heading1(doc, text):
    """Heading 1: Times New Roman, 18pt, bold, black."""
    p = doc.add_paragraph()
    p.style = doc.styles['Heading 1']
    # Clear default runs if style added some
    for r in p.runs:
        r.clear()
    p._p.clear_content()
    add_run(p, text, size_emu=228600, bold=True)
    return p

def add_heading2(doc, text):
    """Heading 2: Times New Roman, 14pt, bold, black."""
    p = doc.add_paragraph()
    p.style = doc.styles['Heading 2']
    p._p.clear_content()
    add_run(p, text, size_emu=EMU_14PT, bold=True)
    return p

def insert_figure(doc, rel_filename, caption, width_inches=5.5):
    """Insert a figure image with a caption, centered."""
    full_path = os.path.join(FIGURES_DIR, rel_filename)
    if not os.path.exists(full_path):
        print(f"  WARNING: Figure not found: {full_path}")
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_img = p_img.add_run()
    run_img.add_picture(full_path, width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(12)
    add_run(p_cap, caption, size_emu=EMU_12PT, bold=True, italic=True)

def add_table_header_cell(cell, text):
    cell.paragraphs[0]._p.clear_content()
    # Shading
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="D9E2F3"/>')
    tcPr.append(shd)
    p = cell.paragraphs[0]
    add_run(p, text, size_emu=EMU_12PT, bold=True)

def add_table_cell(cell, text, bold=False):
    cell.paragraphs[0]._p.clear_content()
    p = cell.paragraphs[0]
    add_run(p, text, size_emu=EMU_10PT, bold=bold)


def build():
    print("Opening template document...")
    doc = Document(TEMPLATE_PATH)

    # The template already contains front matter (Title, Certificate, Declaration, Acknowledgement, Abstract, etc.)
    # We need to find where the content chapters start and append after the existing content.
    # Strategy: keep all existing paragraphs (the template), then append our extended chapters.

    # Count existing paragraphs to know the template end point
    existing_count = len(doc.paragraphs)
    print(f"Template has {existing_count} paragraphs, {len(doc.tables)} tables")

    # Now append the full content after what already exists in the template.
    # The template already has a complete report - we'll add a section break
    # and then write our expanded content.

    # Actually, the best approach: since the template IS a complete report,
    # we use it directly. All front matter + formatting is preserved.
    # The user just wants the same template with more content and diagrams.
    # So we'll add diagrams into the existing structure by appending at the end.

    # Let's find where each chapter starts in the template
    chapter_markers = {}
    for idx, para in enumerate(doc.paragraphs):
        txt = para.text.strip()
        if txt.startswith("Chapter 1") or txt.startswith("1 Introduction") or txt == "1\tIntroduction":
            chapter_markers['ch1'] = idx
        elif txt.startswith("Chapter 2") or txt.startswith("2 Literature") or txt == "2\tLiterature survey":
            chapter_markers['ch2'] = idx
        elif txt.startswith("Chapter 3") or txt.startswith("3 Problem") or txt.startswith("3\tProblem"):
            chapter_markers['ch3'] = idx
        elif txt.startswith("Chapter 4") or txt.startswith("4 Implementation") or txt.startswith("4\tImplementation"):
            chapter_markers['ch4'] = idx
        elif txt.startswith("Chapter 5") or txt.startswith("5 Conclusion") or txt.startswith("5\tConclusion"):
            chapter_markers['ch5'] = idx
        # Also search for heading-style
        if para.style and para.style.name == 'Heading 1':
            if '1' in txt and ('introduction' in txt.lower() or 'intro' in txt.lower()):
                chapter_markers['ch1'] = idx
            elif '2' in txt and 'literature' in txt.lower():
                chapter_markers['ch2'] = idx

    print(f"Found chapter markers: {chapter_markers}")

    # Let's just scan all paragraphs to understand structure
    print("\nScanning all heading-level paragraphs:")
    for idx, para in enumerate(doc.paragraphs):
        if para.style and para.style.name in ('Heading 1', 'Heading 2', 'Title'):
            print(f"  [{idx}] Style={para.style.name}: {para.text[:80]}")

    # Print last 5 paragraphs
    print(f"\nLast 10 paragraphs:")
    for idx in range(max(0, existing_count-10), existing_count):
        print(f"  [{idx}] {doc.paragraphs[idx].text[:80]}")

    print(f"\nTemplate analysis complete. Proceeding to inject diagrams and append expanded content...")

    # =====================================================================
    # APPROACH: The template already has full content. We will:
    # 1. Insert diagrams at appropriate positions by appending after specific paragraphs
    # 2. Since python-docx doesn't support inserting in the middle easily,
    #    we'll append diagrams and additional literature review papers at the end.
    # Actually, let's do it properly by manipulating the XML element tree.
    # =====================================================================

    # Helper to insert elements after a specific paragraph
    def insert_after_paragraph(ref_para, new_element):
        """Insert new_element immediately after ref_para in the document body."""
        ref_para._p.addnext(new_element)

    # Find key paragraphs to insert diagrams after
    all_paras = doc.paragraphs

    # Let's find where to insert figures
    for idx, para in enumerate(all_paras):
        txt = para.text.strip().lower()

        # After "1.1" or intro overview - insert fig_lifecycle
        if ('1.1' in txt or 'overview' in txt or 'background' in txt) and idx < 120:
            # We'll insert after the section's last paragraph before 1.2
            pass  # We'll handle this more carefully

    # Since inserting in the middle of an existing doc is complex, let's use a cleaner
    # approach: COPY the template to get all the XML/styling/borders/logos, then
    # CLEAR the body and rebuild it programmatically with the exact same styles.

    # =====================================================================
    # FRESH APPROACH: Copy template to preserve XML skeleton (borders, styles,
    # embedded resources), then clear body and rebuild with matching styles
    # =====================================================================
    import shutil
    import tempfile

    # Save a temp copy
    temp_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_temp_template.docx')
    shutil.copy2(TEMPLATE_PATH, temp_path)

    doc = Document(temp_path)

    # Get the body element
    body = doc.element.body

    # Remove ALL existing paragraphs and tables from the body, but keep sectPr (sections)
    sectPrs = body.findall(qn('w:sectPr'))
    for child in list(body):
        tag = child.tag
        if tag == qn('w:sectPr'):
            continue  # Keep section properties (borders, margins)
        body.remove(child)

    print("Cleared template body, preserved sections/borders/styles.")

    # Now we have a clean doc with the template's:
    # - Page borders (thinThickSmallGap)
    # - Styles (Default=TNR 12pt black, Heading1=TNR 18pt bold, Heading2=TNR 14pt bold)
    # - Embedded image resources (logos)
    # - Section margins

    # We need to re-insert the logos. Get the image relationships from the original template.
    # The images are stored in the docx package - they're still there since we didn't modify the package.

    # =====================================================================
    # REBUILD THE DOCUMENT
    # =====================================================================

    # Helper: get the logo image paths from the template's extracted images
    logo1_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template_images', 'image_1.jpeg')
    logo2_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template_images', 'image_2.jpeg')
    logo3_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'template_images', 'image_3.jpeg')

    # ========================== TITLE PAGE ==========================
    print("Building Title Page...")

    # College name - 17pt bold centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    # Insert logos inline with text
    r_logo1 = p.add_run()
    if os.path.exists(logo1_path):
        r_logo1.add_picture(logo1_path, width=Inches(0.77))
    add_run(p, "  DAYANANDA SAGAR COLLEGE OF ENGINEERING  ", size_emu=EMU_17PT, bold=True)
    r_logo2 = p.add_run()
    if os.path.exists(logo2_path):
        r_logo2.add_picture(logo2_path, width=Inches(0.81))

    # Affiliation lines - 10pt centered
    for line in [
        "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi, ",
        "Approved by AICTE and UGC, Accredited by NAAC with 'A' grade & ISO 9001 – 2015 Certified Institution)"
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(0)
        add_run(p, line, size_emu=EMU_10PT)

    # Address - 12pt centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "Shavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", size_emu=EMU_12PT)

    # Blank line
    doc.add_paragraph()

    # Department - 14pt bold centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    add_run(p, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", size_emu=EMU_14PT, bold=True)

    # NBA - 12pt centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "(Accredited by NBA Tier 1: 2025-2028)", size_emu=EMU_12PT)

    doc.add_paragraph()

    # Project Phase line - 14pt bold centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "Project Phase- I Report on", size_emu=EMU_14PT, bold=True)

    # Course code - 16pt bold centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "[22CS76]", size_emu=EMU_16PT, bold=True)

    # Project title - 16pt bold centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "TrustGuardAI: A Multi-Signal Transformer Representation Framework for Detecting Training-Data Poisoning and Backdoors in NLP", size_emu=EMU_16PT, bold=True)

    doc.add_paragraph()

    # Submitted in partial fulfillment - 14pt bold italic centered
    for line in [
        "Submitted in partial fulfillment for the award of the Degree of",
        "",
        "Bachelor of Engineering",
        "in",
        "Computer Science and Engineering"
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(0)
        if line == "":
            continue
        if "Submitted" in line:
            add_run(p, line, size_emu=EMU_14PT, bold=True, italic=True)
        else:
            add_run(p, line, size_emu=EMU_16PT, bold=True)

    doc.add_paragraph()

    # Submitted by - 14pt bold italic centered
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    add_run(p, "Submitted by", size_emu=EMU_14PT, bold=True, italic=True)

    # Student table
    table_stu = doc.add_table(rows=3, cols=2)
    table_stu.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row_idx, (name, usn) in enumerate([
        ("Anshul Prakash", "1DS22CS034"),
        ("Aditya Kapde", "1DS22CS014"),
        ("Abish Barnodia", "1DS22CS004"),
    ]):
        c0, c1 = table_stu.rows[row_idx].cells
        add_run(c0.paragraphs[0], name, size_emu=EMU_12PT, bold=True)
        c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        add_run(c1.paragraphs[0], usn, size_emu=EMU_12PT)

    doc.add_paragraph()

    # Guide info
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    add_run(p, "Under the Guidance of", size_emu=EMU_14PT, bold=True, italic=True)

    for line in ["[Name of the Guide]", "[Designation]", "Department of Computer Science and Engineering", "DSCE, Bengaluru"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        add_run(p, line, size_emu=EMU_12PT)

    doc.add_paragraph()
    doc.add_paragraph()

    # VTU details - 16pt bold centered
    for line in ["VISVESVARAYA TECHNOLOGICAL UNIVERSITY", "JNANASANGAMA, BELAGAVI-590018, KARNATAKA, INDIA", "2026-27"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run(p, line, size_emu=EMU_16PT, bold=True)

    doc.add_page_break()

    # ========================== CERTIFICATE PAGE ==========================
    print("Building Certificate Page...")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", size_emu=EMU_17PT, bold=True)

    for line in [
        "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi, ",
        "Approved by AICTE and UGC, Accredited by NAAC with 'A' grade & ISO 9001 – 2015 Certified Institution)"
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(0)
        add_run(p, line, size_emu=EMU_10PT)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "Shavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", size_emu=EMU_12PT)

    doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    add_run(p, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", size_emu=EMU_14PT, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "(Accredited by NBA Tier 1: 2025-2028)", size_emu=EMU_12PT)

    # Logo on certificate page
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(logo3_path):
        p.add_run().add_picture(logo3_path, width=Inches(1.09))

    # CERTIFICATE heading
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    add_run(p, "CERTIFICATE", size_emu=EMU_16PT, bold=False, underline=True)

    doc.add_paragraph()

    # Certificate body - 12pt, JUSTIFY, line-spacing 2.0
    cert_text = (
        'Certified that the project report entitled \u201cTrustGuardAI: A Multi-Signal Transformer Representation '
        'Framework for Detecting Training-Data Poisoning and Backdoors in NLP\u201d carried out by '
        'Anshul Prakash (1DS22CS034), Aditya Kapde (1DS22CS014), Abish Barnodia (1DS22CS004), '
        'bonafide students of DAYANANDA SAGAR COLLEGE OF ENGINEERING, an autonomous institution affiliated to VTU, '
        'Belagavi, in partial fulfillment for the award of Degree of Bachelor of Engineering in Computer Science and '
        'Engineering during the year 2026-2027. It is certified that all corrections/suggestions indicated for '
        'Internal Assessment have been incorporated in the report deposited in the departmental library. The Project '
        'Phase-I report has been approved as it satisfies the academic requirements with respect to the work '
        'prescribed for the said Degree.'
    )
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 2.0
    add_run(p, cert_text, size_emu=EMU_12PT)

    # Signature lines
    for _ in range(3):
        doc.add_paragraph()

    sig_table = doc.add_table(rows=1, cols=3)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for ci, text in enumerate([
        "Signature of the Guide\n\n[Guide Name]\n[Designation]\nDept. of CSE, DSCE",
        "Signature of the HoD\n\nDr. Ramesh Babu D R\nVice Principal & HOD\nDept. of CSE, DSCE",
        "Signature of the Principal\n\nDr. B G Prasad\nPrincipal\nDSCE, Bengaluru"
    ]):
        c = sig_table.rows[0].cells[ci]
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_run(c.paragraphs[0], text, size_emu=EMU_10PT, bold=True)

    doc.add_paragraph()
    p = doc.add_paragraph()
    add_run(p, "Name of the Examiners                                                           Signature with date", size_emu=EMU_12PT, bold=True)
    p = doc.add_paragraph()
    add_run(p, "1. ................................................................              ................................................................", size_emu=EMU_12PT)
    p = doc.add_paragraph()
    add_run(p, "2. ................................................................              ................................................................", size_emu=EMU_12PT)

    doc.add_page_break()

    # ========================== DECLARATION PAGE ==========================
    print("Building Declaration Page...")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "DAYANANDA SAGAR COLLEGE OF ENGINEERING", size_emu=EMU_17PT, bold=True)

    for line in [
        "(An Autonomous Institute affiliated to Visvesvaraya Technological University (VTU), Belagavi, ",
        "Approved by AICTE and UGC, Accredited by NAAC with 'A' grade & ISO 9001 – 2015 Certified Institution)"
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.space_after = Pt(0)
        add_run(p, line, size_emu=EMU_10PT)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "Shavige Malleshwara Hills, Kumaraswamy Layout, Bengaluru-560 111, India", size_emu=EMU_12PT)

    doc.add_paragraph()

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.15
    add_run(p, "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", size_emu=EMU_14PT, bold=True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(0)
    add_run(p, "(Accredited by NBA Tier 1: 2025-2028)", size_emu=EMU_12PT)

    # Logo
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(logo3_path):
        p.add_run().add_picture(logo3_path, width=Inches(1.14))

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    add_run(p, "DECLARATION", size_emu=EMU_16PT, bold=False, underline=True)

    doc.add_paragraph()

    decl_text = (
        'We, Anshul Prakash (1DS22CS034), Aditya Kapde (1DS22CS014), and Abish Barnodia (1DS22CS004), '
        'students of Bachelor of Engineering in Computer Science and Engineering at Dayananda Sagar College of '
        'Engineering, Bengaluru, hereby declare that the project work entitled \u201cTrustGuardAI: A Multi-Signal '
        'Transformer Representation Framework for Detecting Training-Data Poisoning and Backdoors in NLP\u201d '
        'has been independently carried out by us under the supervision and guidance of [Guide Name], [Designation], '
        'Department of Computer Science and Engineering, DSCE, Bengaluru, and is submitted in partial fulfillment '
        'of the requirements for the award of the Degree of Bachelor of Engineering in Computer Science and '
        'Engineering by Visvesvaraya Technological University (VTU), Belagavi during the academic year 2026-2027.\n\n'
        'We further declare that we have not submitted this report either in part or in full to any other '
        'university or institute for the award of any degree or diploma.'
    )
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 2.0
    add_run(p, decl_text, size_emu=EMU_12PT)

    for _ in range(2):
        doc.add_paragraph()

    p = doc.add_paragraph()
    add_run(p, "Anshul Prakash (1DS22CS034)", size_emu=EMU_12PT, bold=True)
    p = doc.add_paragraph()
    add_run(p, "Aditya Kapde (1DS22CS014)", size_emu=EMU_12PT, bold=True)
    p = doc.add_paragraph()
    add_run(p, "Abish Barnodia (1DS22CS004)", size_emu=EMU_12PT, bold=True)

    doc.add_paragraph()
    p = doc.add_paragraph()
    add_run(p, "Place: Bengaluru", size_emu=EMU_12PT)
    p = doc.add_paragraph()
    add_run(p, "Date: November 2026", size_emu=EMU_12PT)

    doc.add_page_break()

    # ========================== ACKNOWLEDGEMENT ==========================
    print("Building Acknowledgement...")
    add_heading1(doc, "ACKNOWLEDGEMENT")

    ack_text = (
        'The satisfaction and euphoria accompanying the successful completion of any task would be incomplete without '
        'the mention of people who made it possible under constant guidance and encouragement. We sincerely thank the '
        'Management of Dayananda Sagar College of Engineering, Bengaluru, for providing the computational '
        'infrastructure and academic research environment.\n\n'
        'We express our sincere regards and thanks to Dr. B G Prasad, Principal, Dayananda Sagar College of Engineering, '
        'Bengaluru. His constant encouragement and valuable support have been an immense help in realizing this project.\n\n'
        'We express our sincere regards and thanks to Dr. Ramesh Babu D R, Vice Principal & Head, Department of Computer Science '
        'and Engineering, Dayananda Sagar College of Engineering, Bengaluru. His incessant encouragement, guidance, and '
        'valuable support gave us the environment to enhance our knowledge and skills.\n\n'
        'We would like to express profound gratitude to our guide [Guide Name], [Designation], Department of Computer Science '
        'and Engineering, Dayananda Sagar College of Engineering, Bengaluru, who has guided us throughout the project.\n\n'
        'We express our sincere thanks to Project Coordinator Dr. S. Keerthi, Associate Professor, and Prof. K. Sandhya, '
        'Assistant Professor for their continuous support and guidance. '
        'We thank all teaching and non-teaching staff of the Department of Computer Science and Engineering for their kind '
        'and constant support.'
    )
    add_body_para(doc, ack_text, line_spacing=2.0)

    doc.add_page_break()

    # ========================== ABSTRACT ==========================
    print("Building Abstract...")
    add_heading1(doc, "ABSTRACT")

    abs_parts = [
        'TrustGuardAI investigates a multi-signal framework for identifying potentially poisoned training examples in NLP '
        'datasets. Deep Natural Language Processing models built upon modern Transformer architectures\u2014such as BERT, RoBERTa, '
        'and DistilBERT\u2014are vulnerable to training-data poisoning and backdoor injection attacks. Adversaries '
        'can inject a small fraction of poisoned sequences into training corpora, '
        'causing fine-tuned models to behave normally on benign inputs while triggering malicious classifications upon '
        'encountering an attacker-defined trigger pattern.',

        'This report presents TrustGuardAI: a multi-signal representation framework for '
        'identifying and quarantining poisoned training examples within the latent feature spaces of Transformer '
        'encoders prior to model deployment. Anchored upon the insights of FLARE (Hou et al., IEEE T-IFS, 2025), TrustGuardAI '
        'formulates four complementary detection signals: (1) Class-Aware Semantic Centroid Distance, (2) Local Neighborhood '
        'Label Discordance via k-NN cross-entropy, (3) Controlled Perturbation Prediction Stability, and (4) Local '
        'Representation Density Outlier Factor.',

        'TrustGuardAI introduces a convex fusion architecture and a leakage-safe '
        'empirical quantile threshold calibration policy tuned strictly on verified clean validation splits. '
        'We design an end-to-end modular pipeline encompassing canonical schema validation, '
        'deterministic attack generation (BadNets, AddSent, Style, Clean-Label), intermediate DistilBERT layer caching, '
        'and automated dataset quarantine.',

        'Keywords: Data poisoning, Backdoor detection, NLP security, DistilBERT, Dataset purification, Supply-chain security.'
    ]
    for part in abs_parts:
        add_body_para(doc, part, line_spacing=2.0)

    doc.add_page_break()

    # ========================== TABLE OF CONTENTS ==========================
    print("Building Table of Contents...")
    add_heading1(doc, "TABLE OF CONTENTS")
    # We'll use simple paragraphs with tab stops to mimic a ToC
    toc_entries = [
        ("Abstract", "iii"), ("Acknowledgement", "iv"), ("List of Figures", "vii"),
        ("List of Tables", "viii"), ("List of Abbreviations", "ix"),
        ("1  Introduction", "1"), ("    1.1  Background and Problem Domain", "1"),
        ("    1.2  The Backdoor Threat in NLP", "3"), ("    1.3  Problem Statement", "5"),
        ("    1.4  Objectives", "7"), ("    1.5  Motivation", "8"),
        ("    1.6  Scope of the Project", "10"), ("    1.7  Methodological Contributions", "11"),
        ("    1.8  Organization of the Report", "12"),
        ("2  Literature Survey", "13"),
    ]
    # Add paper entries
    papers = get_chapter_2_papers()
    for pi in papers:
        short_title = pi['title'][:55] + "..." if len(pi['title']) > 55 else pi['title']
        toc_entries.append((f"    {pi['id']}  {short_title}", str(13 + int(pi['id'].split('.')[1]))))

    toc_entries += [
        ("    2.21  Comparative Synthesis Matrix", "33"), ("    2.22  Research Gaps", "35"),
        ("    2.23  Positioning of FLARE", "36"),
        ("3  Problem Analysis and Design", "37"), ("    3.1  Threat Model", "37"),
        ("    3.2  Mathematical Formulation of Four Signals", "39"),
        ("    3.3  Normalization, Fusion, and Calibration", "43"),
        ("    3.4  Requirements Specifications", "45"), ("    3.5  Hardware and Software", "47"),
        ("    3.6  System Architecture", "48"), ("    3.7  Dataflow Diagram", "50"),
        ("4  Implementation Methodology", "52"), ("    4.1  Module Specifications", "52"),
        ("    4.2  Data Ingestion Pipeline", "54"), ("    4.3  Poisoning Engine", "55"),
        ("    4.4  Representation Extraction", "57"), ("    4.5  Baseline Defenses", "59"),
        ("    4.6  Evaluation Metrics", "61"), ("    4.7  Verification Safeguards", "63"),
        ("5  Conclusion and Future Scope", "65"), ("    5.1  Conclusion", "65"),
        ("    5.2  Future Scope", "66"),
        ("References", "68"), ("Appendix A", "72"), ("Appendix B", "76"),
    ]
    for title, pg in toc_entries:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(0)
        is_main = not title.startswith("    ")
        add_run(p, title, size_emu=EMU_12PT, bold=is_main)
        # Dots and page number
        dots = "." * max(2, 60 - len(title))
        add_run(p, f" {dots} ", size_emu=EMU_12PT)
        add_run(p, pg, size_emu=EMU_12PT, bold=is_main)

    doc.add_page_break()

    # ========================== LIST OF FIGURES ==========================
    print("Building List of Figures...")
    add_heading1(doc, "LIST OF FIGURES")
    fig_list = [
        ("1.1", "Machine Learning Supply Chain Security and Threat Landscape", "2"),
        ("1.2", "Typology of Textual Backdoor Trigger Injections in NLP", "4"),
        ("2.1", "Architectural Comparison: FLARE vs TrustGuardAI", "27"),
        ("3.1", "TrustGuardAI Threat Model and Defender Boundary", "38"),
        ("3.2", "Geometric Intuition of the Four Suspicion Signals", "42"),
        ("3.3", "Normalization, Fusion, and Calibration Pipeline", "44"),
        ("3.4", "Four-Layer Modular System Architecture", "49"),
        ("3.5", "End-to-End Operational Dataflow", "51"),
        ("4.1", "Transformer Representation Extraction Pipeline", "58"),
        ("4.2", "Quarantine and Retraining Evaluation Workflow", "62"),
    ]
    t = doc.add_table(rows=len(fig_list)+1, cols=3)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    add_table_header_cell(t.rows[0].cells[0], "Fig. No.")
    add_table_header_cell(t.rows[0].cells[1], "Figure Caption")
    add_table_header_cell(t.rows[0].cells[2], "Page")
    for idx, (fno, cap, pg) in enumerate(fig_list):
        add_table_cell(t.rows[idx+1].cells[0], f"Fig. {fno}", bold=True)
        add_table_cell(t.rows[idx+1].cells[1], cap)
        add_table_cell(t.rows[idx+1].cells[2], pg)

    doc.add_page_break()

    # ========================== LIST OF TABLES ==========================
    print("Building List of Tables...")
    add_heading1(doc, "LIST OF TABLES")
    tab_list = [
        ("2.1", "Comparative Literature Survey Matrix (20 Papers)", "34"),
        ("3.1", "Four Suspicion Signals: Mathematical Summary", "43"),
        ("3.2", "Functional Requirements", "46"),
        ("3.3", "Hardware and Software Specifications", "47"),
        ("4.1", "Benchmark Datasets", "54"),
        ("4.2", "Attack Parameters", "56"),
        ("4.3", "Evaluation Metrics", "61"),
        ("4.4", "Verification Safeguards", "64"),
    ]
    t = doc.add_table(rows=len(tab_list)+1, cols=3)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    add_table_header_cell(t.rows[0].cells[0], "Table No.")
    add_table_header_cell(t.rows[0].cells[1], "Table Caption")
    add_table_header_cell(t.rows[0].cells[2], "Page")
    for idx, (tno, cap, pg) in enumerate(tab_list):
        add_table_cell(t.rows[idx+1].cells[0], f"Table {tno}", bold=True)
        add_table_cell(t.rows[idx+1].cells[1], cap)
        add_table_cell(t.rows[idx+1].cells[2], pg)

    doc.add_paragraph()

    # ========================== LIST OF ABBREVIATIONS ==========================
    add_heading1(doc, "LIST OF ABBREVIATIONS")
    abbrevs = [
        ("AI", "Artificial Intelligence"), ("API", "Application Programming Interface"),
        ("ASR", "Attack Success Rate"), ("AUROC", "Area Under the ROC Curve"),
        ("BERT", "Bidirectional Encoder Representations from Transformers"),
        ("CLS", "Classification Token"), ("CSV", "Comma-Separated Values"),
        ("DistilBERT", "Distilled BERT"), ("FPR", "False Positive Rate"),
        ("F1", "F1-score"), ("GPU", "Graphics Processing Unit"),
        ("k-NN", "k-Nearest Neighbors"), ("LLM", "Large Language Model"),
        ("LOF", "Local Outlier Factor"), ("ML", "Machine Learning"),
        ("MLOps", "Machine Learning Operations"), ("NLP", "Natural Language Processing"),
        ("ONION", "Outlier-Word-Deletion Backdoor Defense"),
        ("SST-2", "Stanford Sentiment Treebank 2"), ("SVD", "Singular Value Decomposition"),
        ("VTU", "Visvesvaraya Technological University"),
    ]
    t = doc.add_table(rows=len(abbrevs)+1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    add_table_header_cell(t.rows[0].cells[0], "Abbreviation")
    add_table_header_cell(t.rows[0].cells[1], "Full description")
    for idx, (ab, desc) in enumerate(abbrevs):
        add_table_cell(t.rows[idx+1].cells[0], ab, bold=True)
        add_table_cell(t.rows[idx+1].cells[1], desc)

    doc.add_page_break()

    # ========================== CHAPTER 1: INTRODUCTION ==========================
    print("Building Chapter 1...")
    ch1 = get_chapter_1_content()

    add_heading1(doc, "1  Introduction")

    add_heading2(doc, "1.1  Background and Problem Domain")
    for txt in ch1["sections"][0][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_lifecycle.png', 'Figure 1.1: Machine Learning Supply Chain Security and Threat Landscape')

    add_heading2(doc, "1.2  The Backdoor and Training-Data Poisoning Threat in NLP")
    for txt in ch1["sections"][1][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_nlp_triggers.png', 'Figure 1.2: Typology of Textual Backdoor Trigger Injections in NLP')

    add_heading2(doc, "1.3  Problem Statement")
    for txt in ch1["sections"][2][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "1.4  Objectives of the Project")
    for txt in ch1["sections"][3][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "1.5  Motivation")
    for txt in ch1["sections"][4][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "1.6  Scope of the Project")
    for txt in ch1["sections"][5][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "1.7  Methodological Contributions")
    for txt in ch1["sections"][6][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "1.8  Organization of the Report")
    for txt in ch1["sections"][7][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    doc.add_page_break()

    # ========================== CHAPTER 2: LITERATURE SURVEY ==========================
    print("Building Chapter 2 (20 papers)...")
    add_heading1(doc, "2  Literature Survey")
    add_body_para(doc, "This chapter presents a structured review of twenty peer-reviewed research papers across attack methods, model-centric defenses, representation-based dataset purification, and NLP-specific defenses.", line_spacing=2.0)

    for p_info in papers:
        add_heading2(doc, f"{p_info['id']}  {p_info['title']}")
        add_body_para(doc, f"Authors: {p_info['authors']}, {p_info['venue']}.", bold=True, italic=True, line_spacing=2.0, space_after=4)
        add_body_para(doc, f"Problem and approach: {p_info['problem']} {p_info['approach']}", line_spacing=2.0, space_after=4)
        add_body_para(doc, f"Key findings: {p_info['findings']}", line_spacing=2.0, space_after=4)
        add_body_para(doc, f"Relevance to TrustGuardAI: {p_info['relevance']}", line_spacing=2.0, space_after=4)
        add_body_para(doc, f"Limitations: {p_info['limitations']}", line_spacing=2.0, space_after=8)

        # Insert FLARE comparison diagram after base paper
        if p_info['id'] == '2.15':
            insert_figure(doc, 'fig_flare_vs_tg.png', 'Figure 2.1: Architectural Comparison \u2013 FLARE vs TrustGuardAI')

    # Comparative synthesis table
    add_heading2(doc, "2.21  Comparative Synthesis Matrix")
    matrix_rows = [
        ("BadNets [1]", "Attack", "Token Injection", "Vision", "Foundational backdoor paradigm"),
        ("Targeted Attacks [2]", "Attack", "Data Poisoning", "Vision", "1% data controls 90%+ ASR"),
        ("Trojaning [3]", "Attack", "Weight Inversion", "General", "Internal neurons encode shortcuts"),
        ("Poison Frogs [4]", "Stealthy", "Feature Collision", "Vision", "Clean-label bypasses audits"),
        ("Label-Consistent [5]", "Stealthy", "Adversarial Masking", "Vision", "Robust features suppressed"),
        ("Hidden Trigger [6]", "Stealthy", "Latent Optimization", "Vision", "Trigger absent from data"),
        ("Neural Cleanse [7]", "Model Def.", "Trigger Inversion", "Post-Train", "MAD anomaly detection"),
        ("STRIP [8]", "Runtime Def.", "Entropy Perturbation", "Test-Time", "Low-entropy invariance"),
        ("Fine-Pruning [9]", "Model Def.", "Neuron Pruning", "Post-Train", "Dormant neurons encode backdoor"),
        ("Spectral Sig. [10]", "Data Def.", "SVD", "Pre-Train", "Top singular vector separates poison"),
        ("Act. Clustering [11]", "Data Def.", "2-Means", "Pre-Train", "Activations form sub-clusters"),
        ("SPECTRE [12]", "Data Def.", "Robust Stats", "Pre-Train", "Quantum entropy scoring"),
        ("ABL [13]", "Train Def.", "Loss Trajectories", "In-Train", "Early-epoch poison separation"),
        ("Decoupled [14]", "Train Def.", "Self-Supervised", "In-Train", "Decouples features from labels"),
        ("FLARE [15]", "Data Def.", "Multi-Layer", "Generic", "Multi-layer activation analysis"),
        ("DistilBERT [16]", "Backbone", "Distillation", "NLP", "97% of BERT, 40% fewer params"),
        ("LOF [17]", "Anomaly", "Density", "General", "Local reachability density"),
        ("ONION [18]", "NLP Def.", "Perplexity", "NLP", "Fails on fluent triggers"),
        ("RAP [19]", "NLP Def.", "Perturbation", "NLP", "Backdoor prediction invariance"),
        ("Weight Poison [20]", "Attack", "Embedding", "NLP", "Pre-trained checkpoint backdoors"),
    ]
    t = doc.add_table(rows=len(matrix_rows)+1, cols=5)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for ci, h in enumerate(["Study", "Category", "Observable", "Modality", "Key Finding"]):
        add_table_header_cell(t.rows[0].cells[ci], h)
    for ri, (s, cat, obs, mod, kf) in enumerate(matrix_rows):
        for ci, val in enumerate([s, cat, obs, mod, kf]):
            add_table_cell(t.rows[ri+1].cells[ci], val, bold=(ci==0))

    add_heading2(doc, "2.22  Critical Identification of Research Gaps")
    gaps = [
        "1. Single-Observable Vulnerability Gap: Existing NLP defenses rely on a single diagnostic (perplexity or entropy). Adversaries bypass perplexity checks with fluent phrase or syntactic triggers. No framework unifies semantic distance, k-NN discordance, perturbation stability, and density into a single NLP detector.",
        "2. Data Auditability and Quarantine Gap: Most defenses operate post-training at the model level. They leave the training repository contaminated. Enterprise MLOps requires auditable, pre-training dataset purification.",
        "3. Data Leakage and Calibration Gap: Many defenses calibrate thresholds using oracle poison labels or test sets. A mathematically grounded calibration framework operating on modest, verified clean validation data is needed."
    ]
    for g in gaps:
        add_body_para(doc, g, line_spacing=2.0)

    add_heading2(doc, "2.23  Positioning of the Base Paper: FLARE")
    add_body_para(doc, "FLARE (Hou et al., IEEE T-IFS 2025) established a new standard in dataset purification by demonstrating that backdoor shortcuts leave abnormal activation traces across intermediate hidden layers. TrustGuardAI adopts FLARE\u2019s principle that deep latent representations carry the structural imprint of backdoor poisoning. TrustGuardAI innovates beyond FLARE in three ways: (1) NLP modality specialization, (2) a four-signal fusion architecture instead of multi-layer subspace optimization, and (3) MLOps-ready quarantine governance with validation-only calibration.", line_spacing=2.0)

    doc.add_page_break()

    # ========================== CHAPTER 3 ==========================
    print("Building Chapter 3...")
    ch3 = get_chapter_3_content()
    add_heading1(doc, "3  Problem Analysis and Design")

    add_heading2(doc, "3.1  Detailed Threat Model")
    for txt in ch3["sections"][0][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_threat_model.png', 'Figure 3.1: TrustGuardAI Threat Model and Defender Boundary')

    add_heading2(doc, "3.2  Mathematical Formulation of the Four Signals")
    for txt in ch3["sections"][1][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_multi_signal_geom.png', 'Figure 3.2: Geometric Intuition of the Four Orthogonal Suspicion Signals')

    add_heading2(doc, "3.3  Normalization, Fusion, and Calibration")
    for txt in ch3["sections"][2][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_pipeline.png', 'Figure 3.3: Normalization, Convex Fusion, and Quantile Calibration Pipeline')

    add_heading2(doc, "3.4  Requirements Specifications")
    for txt in ch3["sections"][3][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "3.5  Hardware and Software Specifications")
    for txt in ch3["sections"][4][1]:
        add_body_para(doc, txt, line_spacing=2.0)

    add_heading2(doc, "3.6  System Architecture")
    for txt in ch3["sections"][5][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_sys_arch.png', 'Figure 3.4: TrustGuardAI Four-Layer Modular System Architecture')

    add_heading2(doc, "3.7  Data Flow and Sequence Architecture")
    for txt in ch3["sections"][6][1]:
        add_body_para(doc, txt, line_spacing=2.0)
    insert_figure(doc, 'fig_dataflow.png', 'Figure 3.5: End-to-End Operational Dataflow')

    doc.add_page_break()

    # ========================== CHAPTER 4 ==========================
    print("Building Chapter 4...")
    ch4 = get_chapter_4_content()
    add_heading1(doc, "4  Implementation Methodology")

    for sec_title, paras in ch4["sections"]:
        sec_num = sec_title.split(" ")[0]
        add_heading2(doc, sec_title)
        for txt in paras:
            add_body_para(doc, txt, line_spacing=2.0)
        if sec_num == "4.4":
            insert_figure(doc, 'fig_extraction.png', 'Figure 4.1: Transformer Representation Extraction and Caching Pipeline')
        elif sec_num == "4.6":
            insert_figure(doc, 'fig_purification_eval.png', 'Figure 4.2: Quarantine and Retraining Evaluation Workflow')

    doc.add_page_break()

    # ========================== CHAPTER 5 ==========================
    print("Building Chapter 5...")
    ch5 = get_chapter_5_content()
    add_heading1(doc, "5  Conclusion and Future Scope")
    for sec_title, paras in ch5["sections"]:
        add_heading2(doc, sec_title)
        for txt in paras:
            add_body_para(doc, txt, line_spacing=2.0)

    doc.add_page_break()

    # ========================== REFERENCES ==========================
    print("Building References...")
    add_heading1(doc, "References")
    refs = [
        "[1] T. Gu, K. Liu, B. Dolan-Gavitt, and S. Garg, \u201cBadNets: Evaluating Backdooring Attacks on Deep Neural Networks,\u201d IEEE Access, vol. 7, pp. 47230\u201347244, 2019.",
        "[2] X. Chen, C. Liu, B. Li, K. Lu, and D. Song, \u201cTargeted Backdoor Attacks on Deep Learning Systems Using Data Poisoning,\u201d arXiv:1712.05526, 2017.",
        "[3] Y. Liu et al., \u201cTrojaning Attack on Neural Networks,\u201d in NDSS, 2018.",
        "[4] A. Shafahi et al., \u201cPoison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks,\u201d in NeurIPS, vol. 31, pp. 6106\u20136116, 2018.",
        "[5] A. Turner, D. Tsipras, and A. Madry, \u201cLabel-Consistent Backdoor Attacks,\u201d arXiv:1912.02771, 2019.",
        "[6] A. Saha, A. Subramanya, and H. Pirsiavash, \u201cHidden Trigger Backdoor Attacks,\u201d in AAAI, vol. 34, no. 7, pp. 11957\u201311965, 2020.",
        "[7] B. Wang et al., \u201cNeural Cleanse: Identifying and Mitigating Backdoor Attacks in Neural Networks,\u201d in IEEE S&P, pp. 707\u2013723, 2019.",
        "[8] Y. Gao et al., \u201cSTRIP: A Defence Against Trojan Attacks on Deep Neural Networks,\u201d in ACSAC, pp. 113\u2013125, 2019.",
        "[9] K. Liu, B. Dolan-Gavitt, and S. Garg, \u201cFine-Pruning: Defending Against Backdooring Attacks on Deep Neural Networks,\u201d in RAID, pp. 273\u2013294, 2018.",
        "[10] B. Tran, J. Li, and A. Madry, \u201cSpectral Signatures in Backdoor Attacks,\u201d in NeurIPS, vol. 31, pp. 8000\u20138010, 2018.",
        "[11] B. Chen et al., \u201cDetecting Backdoor Attacks on Deep Neural Networks via Activation Clustering,\u201d arXiv:1811.03728, 2018.",
        "[12] K. Hayase et al., \u201cSPECTRE: Defending Against Backdoor Attacks Using Robust Statistics,\u201d in IEEE S&P, pp. 1173\u20131188, 2021.",
        "[13] Y. Li et al., \u201cAnti-Backdoor Learning: Training-time Backdoor Detection and Mitigation,\u201d in NeurIPS, vol. 34, pp. 25853\u201325865, 2021.",
        "[14] Y. Huang, Y. Zou, et al., \u201cBackdoor Defense via Decoupling the Training Process,\u201d in ICLR, 2022.",
        "[15] L. Hou, C. Wu, L. Wang, et al., \u201cFLARE: Toward Universal Dataset Purification Against Backdoor Attacks,\u201d IEEE T-IFS, vol. 20, pp. 6459\u20136473, 2025.",
        "[16] V. Sanh et al., \u201cDistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter,\u201d arXiv:1910.01108, 2019.",
        "[17] M. M. Breunig et al., \u201cLOF: Identifying Density-Based Local Outliers,\u201d ACM SIGMOD, vol. 29, no. 2, pp. 93\u2013104, 2000.",
        "[18] F. Qi et al., \u201cONION: A Simple and Effective Defense Against Textual Backdoor Attacks,\u201d in EMNLP, pp. 9558\u20139566, 2021.",
        "[19] Y. Yang et al., \u201cRAP: Robustness-Aware Perturbations for Backdoor Detection in NLP,\u201d in EMNLP, pp. 8365\u20138381, 2021.",
        "[20] K. Kurita, P. Michel, and G. Neubig, \u201cWeight Poisoning Attacks on Pretrained Models,\u201d in ACL, pp. 2793\u20132806, 2020.",
    ]
    for r in refs:
        add_body_para(doc, r, line_spacing=1.5, space_after=4)

    doc.add_page_break()

    # ========================== APPENDIX A ==========================
    print("Building Appendix A...")
    add_heading1(doc, "Appendix A: Formal Algorithmic Pseudocodes")

    algo1 = """ALGORITHM 1: TrustGuardAI Multi-Signal Extraction and Sample Scoring
Input: D_train, D_val, encoder phi, classifier h, k, M, sigma_p
Output: S in R^{N x 4}

1. For each class c: mu_c = mean(phi(x) for (x,y) in D_val if y=c)
2. Z_train = [phi(x_1), ..., phi(x_N)]
3. Build k-NN index over Z_train
4. For i = 1 to N:
5.   S_semantic[i] = 1 - cos(z_i, mu_{y_i})
6.   N_k = k nearest neighbors of z_i
7.   p_i(c) = fraction of N_k with label c
8.   S_knn[i] = -log(p_i(y_i)) + lambda * H(p_i)
9.   Generate M perturbations, compute variance v_i
10.  S_perturb[i] = exp(-v_i / sigma_p^2)
11.  Compute LOF: S_density[i] = mean(lrd(o)/lrd(z_i)) for o in N_k
12. Return [S_semantic, S_knn, S_perturb, S_density]"""
    add_body_para(doc, algo1, line_spacing=1.15, space_after=12)

    algo2 = """ALGORITHM 2: Validation-Quantile Threshold Calibration and Purification
Input: S_train, S_val, weights w, FPR budget alpha_fp
Output: D_purified, D_quarantine

1. For k=1..4: compute q_01, q_99 from S_val
2. Normalize: S_norm = clip((S - q_01) / (q_99 - q_01), 0, 1)
3. Composite: S_comp = sum(w_k * S_norm_k)
4. tau* = (1 - alpha_fp) quantile of S_comp on D_val
5. For each training sample:
6.   If S_comp >= tau*: quarantine
7.   Else: accept into D_purified
8. Return D_purified, D_quarantine"""
    add_body_para(doc, algo2, line_spacing=1.15, space_after=12)

    doc.add_page_break()

    # ========================== APPENDIX B ==========================
    print("Building Appendix B...")
    add_heading1(doc, "Appendix B: Engineering Data Schemas")

    schema_text = """// Canonical Ingestion Sample Schema (JSON Schema v7)
{
  "required": ["sample_id", "text", "label", "split"],
  "properties": {
    "sample_id": {"type": "string"},
    "text": {"type": "string", "minLength": 1},
    "label": {"type": "integer", "minimum": 0},
    "split": {"enum": ["train", "val", "test"]},
    "poison_ground_truth": {"type": ["boolean", "null"]}
  }
}

// Quarantine Audit Log Record Schema
{
  "required": ["sample_id", "composite_score", "threshold", "decision"],
  "properties": {
    "sample_id": {"type": "string"},
    "composite_score": {"type": "number"},
    "threshold": {"type": "number"},
    "decision": {"enum": ["QUARANTINE", "ACCEPT"]},
    "signal_breakdown": {
      "properties": {
        "semantic": {"type": "number"},
        "knn": {"type": "number"},
        "perturbation": {"type": "number"},
        "density": {"type": "number"}
      }
    }
  }
}"""
    add_body_para(doc, schema_text, line_spacing=1.15)

    # =====================================================================
    # SAVE
    # =====================================================================
    doc.save(OUTPUT_PATH)
    print(f"\n{'='*70}")
    print(f"REPORT SAVED: {OUTPUT_PATH}")
    print(f"{'='*70}")

    # Clean up temp
    try:
        os.remove(temp_path)
    except:
        pass

if __name__ == "__main__":
    build()
