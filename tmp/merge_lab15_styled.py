from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

root=Path(r'D:\Code\github\LAB_AT_BMHTTT')
base=root/'1150080140_DinhNgocMinhKhoi_11_DH_CNPM2_ATBMHTTT_Lab12_13_14.docx'
lab15=root/'LAB15'/'Lab15_CNPM2_1150080140_DinhNgocMinhKhoi.docx'
out=root/'1150080140_DinhNgocMinhKhoi_11_DH_CNPM2_ATBMHTTT_Lab12_13_14_15.docx'
yt='https://youtu.be/ssVcJJJo_vQ'
github='https://github.com/mihkhoi/LAB_AT_BMHTTT/tree/main/LAB15'

def add_hyperlink(paragraph, text, url):
    rel=paragraph.part.relate_to(url,RT.HYPERLINK,is_external=True)
    link=OxmlElement('w:hyperlink');link.set(qn('r:id'),rel)
    run=OxmlElement('w:r');pr=OxmlElement('w:rPr')
    color=OxmlElement('w:color');color.set(qn('w:val'),'0563C1');pr.append(color)
    under=OxmlElement('w:u');under.set(qn('w:val'),'single');pr.append(under)
    run.append(pr);t=OxmlElement('w:t');t.text=text;run.append(t);link.append(run)
    paragraph._p.append(link)

dst=Document(base);src=Document(lab15)
# Update the cover and contents to reflect the additional lab.
for p in dst.paragraphs:
    if 'LAB 12, LAB 13 VÀ LAB 14' in p.text:
        for r in p.runs:
            if 'LAB 12, LAB 13 VÀ LAB 14' in r.text:r.text=r.text.replace('LAB 12, LAB 13 VÀ LAB 14','LAB 12, LAB 13, LAB 14 VÀ LAB 15')
    if p.text=='LAB 14 - Hàm băm, chứng chỉ số và BCrypt\t21':
        p.add_run('\nLAB 15 - An toàn mạng và giám sát hệ thống\tTheo mục lục')
    if 'CỦA LAB 12, LAB 13 VÀ LAB 14' in p.text:
        for r in p.runs:
            if 'CỦA LAB 12, LAB 13 VÀ LAB 14' in r.text:r.text=r.text.replace('CỦA LAB 12, LAB 13 VÀ LAB 14','CỦA LAB 12, LAB 13, LAB 14 VÀ LAB 15')

# Append Lab 15 as a new row to the existing links table and use native clickable links.
links=dst.tables[0]
row=links.add_row()
values=['Lab 15','An toàn mạng và giám sát hệ thống','', '']
for cell,value in zip(row.cells,values):cell.text=value
add_hyperlink(row.cells[2].paragraphs[0],yt,yt)
add_hyperlink(row.cells[3].paragraphs[0],'Lab 15',github)
for cell in row.cells:
    for p in cell.paragraphs:
        for run in p.runs:run.font.size=Pt(10)

# Keep the prior cover and Lab 12–14 report intact. Append the Lab 15 content
# after its own first-page title, with a section heading and matching video link.
intro=dst.add_paragraph('LAB 15\nAN TOÀN MẠNG VÀ GIÁM SÁT HỆ THỐNG',style='Lab Entry')
intro.paragraph_format.page_break_before=True
info=dst.add_paragraph('Video thực hành: ',style='Report Info');add_hyperlink(info,yt,yt)
gh=dst.add_paragraph('GitHub: ',style='Report Info');add_hyperlink(gh,'LAB15 — Mã nguồn và minh chứng',github)

# Copy Lab 15 body elements, omitting its redundant cover/title lines.
body=src._element.body
skip_text={
 'HỌC PHẦN: THỰC HÀNH BẢO MẬT THÔNG TIN NÂNG CAO',
 'BÁO CÁO THỰC HÀNH LAB 6',
 'AN TOÀN MẠNG VÀ GIÁM SÁT HỆ THỐNG',
}
for child in list(body):
    if child.tag==qn('w:sectPr'):continue
    texts=child.xpath('.//w:t/text()')
    plain=''.join(texts).strip()
    if plain in skip_text or not plain:continue
    # Remove the original first heading and its blank spacer; our styled heading is above.
    if plain.startswith('BÁO CÁO THỰC HÀNH LAB 6'):continue
    dst._element.body.insert(len(dst._element.body)-1,deepcopy(child))

dst.core_properties.title='Báo cáo thực hành Lab 12, Lab 13, Lab 14 và Lab 15'
dst.save(out)
print(out)
print('table_rows',len(dst.tables[0].rows),'paragraphs',len(dst.paragraphs),'tables',len(dst.tables))
