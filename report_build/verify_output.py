"""Verify the generated report matches the template formatting."""
import docx
from docx.oxml.ns import qn

doc = docx.Document(r"C:\Users\Abish Barnodia\OneDrive\Desktop\society security\TrustGuardAI_Project_Phase1_Report.docx")

print("=" * 60)
print("OUTPUT REPORT VERIFICATION")
print("=" * 60)

# 1. Check sections / borders
for i, sec in enumerate(doc.sections):
    print(f"\nSection {i}:")
    print(f"  Margins: T={sec.top_margin/914400:.2f}\" B={sec.bottom_margin/914400:.2f}\" L={sec.left_margin/914400:.2f}\" R={sec.right_margin/914400:.2f}\"")
    sectPr = sec._sectPr
    pgBorders = sectPr.findall(qn('w:pgBorders'))
    if pgBorders:
        for pb in pgBorders:
            for side in ['top', 'bottom', 'left', 'right']:
                elem = pb.find(qn(f'w:{side}'))
                if elem is not None:
                    print(f"  Border {side}: val={elem.get(qn('w:val'))}, sz={elem.get(qn('w:sz'))}, color={elem.get(qn('w:color'))}")
    else:
        print("  NO borders")

# 2. Check first paragraph (college name)
p0 = doc.paragraphs[0]
print(f"\nFirst paragraph: '{p0.text[:50]}'")
for r in p0.runs[:3]:
    if r.text.strip():
        print(f"  Run: '{r.text[:30]}' font={r.font.name} size={r.font.size} bold={r.font.bold} color={r.font.color.rgb if r.font.color and r.font.color.rgb else 'N/A'}")

# 3. Count content
total_words = sum(len(p.text.split()) for p in doc.paragraphs)
for t in doc.tables:
    for row in t.rows:
        for c in row.cells:
            total_words += len(c.text.split())

# 4. Count images
img_count = 0
for p in doc.paragraphs:
    drawings = p._p.findall(f'.//{qn("w:drawing")}')
    img_count += len(drawings)

# 5. Count heading styles
h1_count = sum(1 for p in doc.paragraphs if p.style and p.style.name == 'Heading 1')
h2_count = sum(1 for p in doc.paragraphs if p.style and p.style.name == 'Heading 2')

print(f"\nTotal words: {total_words}")
print(f"Paragraphs: {len(doc.paragraphs)}")
print(f"Tables: {len(doc.tables)}")
print(f"Embedded images/drawings: {img_count}")
print(f"Heading 1 count: {h1_count}")
print(f"Heading 2 count: {h2_count}")

# 6. Verify styles exist and match
for sname in ['Default', 'Heading 1', 'Heading 2']:
    try:
        s = doc.styles[sname]
        f = s.font
        print(f"\nStyle '{sname}': font={f.name} size={f.size} bold={f.bold} color={f.color.rgb if f.color and f.color.rgb else 'N/A'}")
    except:
        print(f"\nStyle '{sname}': NOT FOUND")

print("\nVerification complete.")
