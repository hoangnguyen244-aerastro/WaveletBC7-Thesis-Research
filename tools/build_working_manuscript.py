"""Export linked Russian research draft from Markdown to Word with VKR layout.

This is a working scholarly draft, not a fully supervisor-approved finished VKR.
Keeps hyperlinks to DOI/source in the docx. Use the existing official university
title/assignment forms for final submission.
"""
from pathlib import Path
import re
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION_START
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"05_Thesis"/"Word_Drafts"
PARTS=[
("ВВЕДЕНИЕ",ROOT/"05_Thesis/Introduction/DRAFT_RU.md"),
*[(f"ГЛАВА {i}",ROOT/f"05_Thesis/Chapter_{i:02d}/DRAFT_RU.md") for i in range(1,6)]
]
TITLE="ИССЛЕДОВАНИЕ ВЛИЯНИЯ АДАПТИВНОЙ ВЕЙВЛЕТ-ПРЕДОБРАБОТКИ НА КАЧЕСТВО БЛОЧНОГО СЖАТИЯ ТЕКСТУР BC7"

def page(sec):
 sec.page_width=Cm(21);sec.page_height=Cm(29.7)
 sec.left_margin=Cm(3);sec.right_margin=Cm(1.5);sec.top_margin=Cm(2);sec.bottom_margin=Cm(2)

def field(p,instr):
 r=p.add_run()
 a=OxmlElement("w:fldChar");a.set(qn("w:fldCharType"),"begin")
 b=OxmlElement("w:instrText");b.set(qn("xml:space"),"preserve");b.text=" "+instr+" "
 c=OxmlElement("w:fldChar");c.set(qn("w:fldCharType"),"end")
 for x in (a,b,c):r._r.append(x)

def hyperlink(p,text,url):
 rid=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
 link=OxmlElement("w:hyperlink");link.set(qn("r:id"),rid)
 run=OxmlElement("w:r");props=OxmlElement("w:rPr")
 font=OxmlElement("w:rFonts");font.set(qn("w:ascii"),"Times New Roman");font.set(qn("w:hAnsi"),"Times New Roman");props.append(font)
 under=OxmlElement("w:u");under.set(qn("w:val"),"single");props.append(under)
 run.append(props)
 node=OxmlElement("w:t");node.text=text;run.append(node);link.append(run);p._p.append(link)

def inline(p,s):
 s=re.sub(r"\\u0060", "`", s)
 pattern=re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
 cursor=0
 for m in pattern.finditer(s):
  if m.start()>cursor:p.add_run(re.sub(r"\*\*([^*]+)\*\*",r"\1",s[cursor:m.start()]))
  hyperlink(p,m.group(1),m.group(2));cursor=m.end()
 if cursor<len(s):p.add_run(re.sub(r"\*\*([^*]+)\*\*",r"\1",s[cursor:]))

def setup(doc):
 page(doc.sections[0])
 normal=doc.styles["Normal"];normal.font.name="Times New Roman";normal.font.size=Pt(14)
 normal.paragraph_format.line_spacing=1.5
 normal.paragraph_format.space_before=Pt(0);normal.paragraph_format.space_after=Pt(0)
 normal.paragraph_format.first_line_indent=Cm(1.25)
 for name in ("Heading 1","Heading 2","Heading 3"):
  st=doc.styles[name];st.font.name="Times New Roman";st.font.size=Pt(14);st.font.bold=True
  st.font.color.rgb=RGBColor(0,0,0)
  st.paragraph_format.space_before=Pt(0);st.paragraph_format.space_after=Pt(0)
  st.paragraph_format.line_spacing=1.5;st.paragraph_format.first_line_indent=Cm(0)
  st.paragraph_format.keep_with_next=True
  if name=="Heading 1":st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
def content(doc,src):
 lines=src.read_text(encoding="utf-8").splitlines()
 i=0;code=False;table=[]
 def flush_table():
  if not table:return
  # Use a compact Word table; extra long URLs are in prose, not table cells.
  cols=max(len(x) for x in table)
  if cols>5 or any(len(str(y))>90 for x in table for y in x):
   for j,row in enumerate(table):
    p=doc.add_paragraph()
    inline(p, " | ".join(row))
  else:
   tb=doc.add_table(rows=0,cols=cols);tb.style="Table Grid"
   for j,row in enumerate(table):
    cells=tb.add_row().cells
    for k,value in enumerate(row):
     cells[k].text=re.sub(r"\[([^\]]+)\]\(https?://[^)]+\)",r"\1",value)
     for p in cells[k].paragraphs:
      p.paragraph_format.line_spacing=1.1;p.paragraph_format.space_after=Pt(0)
      for run in p.runs:run.font.name="Times New Roman";run.font.size=Pt(10.5)
  table.clear()
 while i<len(lines):
  s=lines[i].strip();i+=1
  if s.startswith("```"):
   flush_table();code=not code;continue
  if code:
   p=doc.add_paragraph(s);p.paragraph_format.first_line_indent=Cm(0);continue
  if not s:flush_table();continue
  if s.startswith("|") and s.endswith("|"):
   if set(s.strip("| -:"))==set():continue
   table.append([x.strip() for x in s.strip("|").split("|")]);continue
  flush_table()
  if s.startswith("# "):
   # Main title in first line of each Markdown file; content exporter controls new page.
   continue
  if s.startswith("## "):p=doc.add_paragraph(s[3:],style="Heading 2")
  elif s.startswith("### "):p=doc.add_paragraph(s[4:],style="Heading 3")
  elif s.startswith("> "):
   p=doc.add_paragraph("Примечание. "+s[2:]);p.paragraph_format.left_indent=Cm(0.5)
  elif s.startswith("- "):
   p=doc.add_paragraph();p.add_run("— ");inline(p,s[2:])
  elif re.match(r"^\d+\.\s",s):p=doc.add_paragraph();inline(p,s)
  else:p=doc.add_paragraph();inline(p,s)
 flush_table()

def master():
 d=Document();setup(d)
 p=d.add_paragraph("[ОФИЦИАЛЬНОЕ НАИМЕНОВАНИЕ УНИВЕРСИТЕТА — УТОЧНИТЬ]")
 p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 p=d.add_paragraph("РАБОЧИЙ НАУЧНЫЙ ТЕКСТ МАГИСТЕРСКОЙ ДИССЕРТАЦИИ")
 p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 p=d.add_paragraph(TITLE);p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 d.add_paragraph("Направление 09.04.02 «Информационные системы и технологии»")
 d.add_paragraph("Санкт-Петербург — 2026/2027")
 d.add_paragraph("Статус: научный черновик, не утверждён научным руководителем.")
 sec=d.add_section(WD_SECTION_START.NEW_PAGE);page(sec);sec.footer.is_linked_to_previous=False
 p=d.add_paragraph("ЗАДАНИЕ НА ВКР",style="Heading 1")
 d.add_paragraph("[ВСТАВИТЬ ОФИЦИАЛЬНОЕ ЗАДАНИЕ]")
 sec=d.add_section(WD_SECTION_START.NEW_PAGE);page(sec);sec.footer.is_linked_to_previous=False
 p=sec.footer.paragraphs[0];p.alignment=WD_ALIGN_PARAGRAPH.CENTER;field(p,"PAGE")
 start=OxmlElement("w:pgNumType");start.set(qn("w:start"),"2");sec._sectPr.append(start)
 d.add_paragraph("ОГЛАВЛЕНИЕ",style="Heading 1")
 p=d.add_paragraph();field(p,'TOC \\o "1-3" \\h \\z \\u')
 for key,source in PARTS:
  d.add_page_break()
  title=source.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
  d.add_paragraph(title,style="Heading 1")
  content(d,source)
 d.add_page_break();d.add_paragraph("ЗАКЛЮЧЕНИЕ",style="Heading 1")
 d.add_paragraph("[Окончательные выводы будут сформулированы после независимой проверки CSV.]")
 d.add_page_break();d.add_paragraph("СПИСОК ЛИТЕРАТУРЫ",style="Heading 1")
 d.add_paragraph("[Список оформляется только после проверки полных метаданных по требованиям кафедры и ГОСТ.]")
 d.add_page_break();d.add_paragraph("ПРИЛОЖЕНИЕ",style="Heading 1")
 d.add_paragraph("[Ссылки на код, хеши, протоколы, таблицы и рисунки.]")
 OUT.mkdir(parents=True,exist_ok=True)
 dest=OUT/"WaveletBC7_Working_Manuscript_RU.docx"
 d.save(dest);print("CREATED",dest,dest.stat().st_size)
 return dest

if __name__=="__main__":master()
