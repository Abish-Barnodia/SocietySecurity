"""
Deep inspection of the uploaded template .docx to extract exact formatting:
- Page margins, borders, dimensions
- Font names, sizes, colors (RGB), bold/italic
- Paragraph alignment, spacing, line spacing
- Table styles, cell shading
- Embedded images (logos) - extract them
- Header/footer content
"""
import docx
from docx.shared import Inches, Pt, Emu
from docx.oxml.ns import qn
import json
import os
import shutil

TEMPLATE_PATH = r"C:\Users\Abish Barnodia\.gemini\antigravity\brain\84cb096e-2952-4271-bbc8-0acfcf962d35\.user_uploaded\media_1794335930527_37a284d1.docx"

doc = docx.Document(TEMPLATE_PATH)

print("=" * 70)
print("SECTION / PAGE LAYOUT")
print("=" * 70)
for i, sec in enumerate(doc.sections):
    print(f"Section {i}:")
    print(f"  Page width:  {sec.page_width}  ({sec.page_width / 914400:.2f} inches)")
    print(f"  Page height: {sec.page_height} ({sec.page_height / 914400:.2f} inches)")
    print(f"  Top margin:  {sec.top_margin}  ({sec.top_margin / 914400:.2f} inches)")
    print(f"  Bottom margin: {sec.bottom_margin} ({sec.bottom_margin / 914400:.2f} inches)")
    print(f"  Left margin: {sec.left_margin} ({sec.left_margin / 914400:.2f} inches)")
    print(f"  Right margin: {sec.right_margin} ({sec.right_margin / 914400:.2f} inches)")
    
    # Check for page borders in XML
    sectPr = sec._sectPr
    pgBorders = sectPr.findall(qn('w:pgBorders'))
    if pgBorders:
        for pb in pgBorders:
            print(f"  PAGE BORDERS FOUND:")
            for side in ['top', 'bottom', 'left', 'right']:
                elem = pb.find(qn(f'w:{side}'))
                if elem is not None:
                    print(f"    {side}: val={elem.get(qn('w:val'))}, sz={elem.get(qn('w:sz'))}, space={elem.get(qn('w:space'))}, color={elem.get(qn('w:color'))}")
    else:
        print("  No page borders")

print()
print("=" * 70)
print("PARAGRAPH-BY-PARAGRAPH FORMATTING (first 80 paragraphs)")
print("=" * 70)

for idx, para in enumerate(doc.paragraphs[:80]):
    text_preview = para.text[:100].replace('\n', '\\n')
    if not text_preview.strip():
        continue
    
    align = para.alignment
    pf = para.paragraph_format
    line_sp = pf.line_spacing
    sp_before = pf.space_before
    sp_after = pf.space_after
    
    print(f"\n--- Para {idx}: \"{text_preview}\"")
    print(f"    Alignment: {align}")
    print(f"    Line spacing: {line_sp}")
    print(f"    Space before: {sp_before}, Space after: {sp_after}")
    
    for r_idx, run in enumerate(para.runs):
        f = run.font
        print(f"    Run {r_idx}: font_name={f.name}, size={f.size}, bold={f.bold}, italic={f.italic}, underline={f.underline}")
        if f.color and f.color.rgb:
            print(f"           color_rgb={f.color.rgb}")
        if f.color and f.color.theme_color:
            print(f"           theme_color={f.color.theme_color}")

print()
print("=" * 70)
print("TABLES")
print("=" * 70)
for t_idx, table in enumerate(doc.tables):
    print(f"\nTable {t_idx}: {len(table.rows)} rows x {len(table.columns)} cols")
    for r_idx, row in enumerate(table.rows):
        if r_idx > 3:
            print("  ... (more rows)")
            break
        for c_idx, cell in enumerate(row.cells):
            txt = cell.text[:50].replace('\n', '\\n')
            print(f"  Row {r_idx}, Col {c_idx}: \"{txt}\"")
            # Check cell shading
            tcPr = cell._tc.tcPr
            if tcPr is not None:
                shd = tcPr.find(qn('w:shd'))
                if shd is not None:
                    print(f"    Shading fill: {shd.get(qn('w:fill'))}, color: {shd.get(qn('w:color'))}")

print()
print("=" * 70)
print("EMBEDDED IMAGES / INLINE SHAPES")
print("=" * 70)
# Extract images from the docx
from docx.opc.constants import RELATIONSHIP_TYPE as RT
rels = doc.part.rels
image_count = 0
os.makedirs('report_build/template_images', exist_ok=True)
for rel_id, rel in rels.items():
    if "image" in rel.reltype:
        image_count += 1
        blob = rel.target_part.blob
        ext = rel.target_ref.split('.')[-1]
        out_path = f'report_build/template_images/image_{image_count}.{ext}'
        with open(out_path, 'wb') as f:
            f.write(blob)
        print(f"  Image {image_count}: {rel.target_ref}, size={len(blob)} bytes -> saved {out_path}")

# Check inline shapes in paragraphs
for idx, para in enumerate(doc.paragraphs):
    drawings = para._p.findall(f'.//{qn("w:drawing")}')
    if drawings:
        for d in drawings:
            # Get extent (size)
            extent = d.find(f'.//{qn("wp:extent")}')
            if extent is not None:
                cx = extent.get('cx')
                cy = extent.get('cy')
                print(f"  Para {idx} has drawing: cx={cx} ({int(cx)/914400:.2f} in), cy={cy} ({int(cy)/914400:.2f} in)")

print()
print("=" * 70)
print("STYLES USED")
print("=" * 70)
used_styles = set()
for para in doc.paragraphs:
    if para.style:
        used_styles.add(para.style.name)
for s in sorted(used_styles):
    style = doc.styles[s]
    f = style.font
    print(f"  Style '{s}': font={f.name}, size={f.size}, bold={f.bold}, italic={f.italic}, color={f.color.rgb if f.color and f.color.rgb else 'N/A'}")

print("\nDone.")
