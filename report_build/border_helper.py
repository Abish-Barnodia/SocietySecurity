import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def add_page_border(section, color="000000", sz="12"):
    """
    Adds a formal academic rectangular page border to a section.
    sz="12" is 1.5pt border.
    """
    sectPr = section._sectPr
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="single" w:sz="{sz}" w:space="24" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="24" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="24" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="24" w:color="{color}"/>'
        f'</w:pgBorders>'
    )
    sectPr.append(pgBorders)

print("Border helper ready")
