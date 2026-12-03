"""Generate editable, Russian VKR templates based on Pamyatka_i_Obraztsy_stranits_VKR.docx."""
from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION_START
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
TITLE="ИССЛЕДОВАНИЕ ВЛИЯНИЯ АДАПТИВНОЙ ВЕЙВЛЕТ-ПРЕДОБРАБОТКИ НА КАЧЕСТВО БЛОЧНОГО СЖАТИЯ ТЕКСТУР BC7"
CHAPTERS=[
("ГЛАВА 1. ОБЗОР МЕТОДОВ СЖАТИЯ ТЕКСТУР И ПОСТАНОВКА ЗАДАЧИ","Текстуры в компьютерной графике|Форматы блочного сжатия|Особенности BC7|Вейвлет-преобразование в обработке изображений|Анализ научных публикаций|Постановка задачи|Выводы"),
("ГЛАВА 2. ТЕОРЕТИЧЕСКИЕ ОСНОВЫ ВЕЙВЛЕТ-ПРЕОБРАЗОВАНИЙ И BC7","Цифровые RGB-изображения|Дискретное вейвлет-преобразование|Вейвлет Хаара|Двумерное одноуровневое DWT|Пороговая обработка|Особенности кодирования BC7|PSNR SSIM MAE Edge MAE|Выводы"),
("ГЛАВА 3. МОДЕЛЬ И АДАПТИВНЫЙ АЛГОРИТМ ПРЕДОБРАБОТКИ","Формализация задачи|Конвейер Wavelet-BC7|Декомпозиция ошибки|Локальная карта границ|Адаптивный и фиксированный порог|Выбор параметров|Алгоритм RGB-предобработки|Сложность и ограничения|Выводы"),
("ГЛАВА 4. ПРОГРАММНАЯ РЕАЛИЗАЦИЯ И МЕТОДИКА ИССЛЕДОВАНИЯ","Требования и архитектура|Python PyWavelets DirectXTex|BC7-кодирование и декодирование|CLI и исследовательский GUI|Набор из 120 RGB-текстур|Протокол V3 train validation test|Метрики и статистика|Воспроизводимость|Выводы"),
("ГЛАВА 5. РЕЗУЛЬТАТЫ ИССЛЕДОВАНИЯ И ОБСУЖДЕНИЕ","Экспериментальная среда|BC7 baseline Fixed Adaptive|Выбор параметров|Анализ категорий материалов|Качество границ|Время обработки|Парный статистический анализ|Ограничения и отрицательные результаты|Практические рекомендации|Выводы")]
def configure(sec):
 sec.page_width=Cm(21);sec.page_height=Cm(29.7);sec.left_margin=Cm(3);sec.right_margin=Cm(1.5);sec.top_margin=Cm(2);sec.bottom_margin=Cm(2)
def fld(p,s):
 r=p.add_run();a=OxmlElement("w:fldChar");a.set(qn("w:fldCharType"),"begin")
 b=OxmlElement("w:instrText");b.set(qn("xml:space"),"preserve");b.text=" "+s+" "
 c=OxmlElement("w:fldChar");c.set(qn("w:fldCharType"),"end")
 for el in [a,b,c]:r._r.append(el)
def pageheading(doc,t):
 p=doc.add_paragraph(t,style="Heading 1");return p
def create(path,chapter=None):
 d=Document();configure(d.sections[0])
 normal=d.styles["Normal"];normal.font.name="Times New Roman";normal.font.size=Pt(14)
 normal.paragraph_format.line_spacing=1.5;normal.paragraph_format.space_before=Pt(0);normal.paragraph_format.space_after=Pt(0);normal.paragraph_format.first_line_indent=Cm(1.25)
 for name in ["Heading 1","Heading 2"]:
  s=d.styles[name];s.font.name="Times New Roman";s.font.size=Pt(14);s.font.bold=True;s.font.color.rgb=RGBColor(0,0,0)
  s.paragraph_format.line_spacing=1.5;s.paragraph_format.space_after=Pt(0);s.paragraph_format.space_before=Pt(0);s.paragraph_format.keep_with_next=True
  s.paragraph_format.first_line_indent=Cm(0);s.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
 p=d.add_paragraph();p.alignment=1;p.add_run("[НАИМЕНОВАНИЕ УНИВЕРСИТЕТА / КАФЕДРЫ — ПРОВЕРИТЬ]")
 d.add_paragraph("\n\n");p=d.add_paragraph("МАГИСТЕРСКАЯ ДИССЕРТАЦИЯ");p.alignment=1
 p=d.add_paragraph(TITLE);p.alignment=1
 d.add_paragraph("09.04.02 «Информационные системы и технологии»")
 d.add_paragraph("Обучающийся: [Ф. И. О.]    Научный руководитель: [Ф. И. О.]")
 d.add_paragraph("Санкт-Петербург — [ГОД]")
 s=d.add_section(WD_SECTION_START.NEW_PAGE);configure(s);s.footer.is_linked_to_previous=False;pageheading(d,"ЗАДАНИЕ НА ВКР");d.add_paragraph("[ВСТАВИТЬ ОФИЦИАЛЬНОЕ ЗАДАНИЕ КАФЕДРЫ]")
 s=d.add_section(WD_SECTION_START.NEW_PAGE);configure(s);s.footer.is_linked_to_previous=False
 p=s.footer.paragraphs[0];p.alignment=1;fld(p,"PAGE")
 start=OxmlElement("w:pgNumType");start.set(qn("w:start"),"2");s._sectPr.append(start)
 pageheading(d,"ОГЛАВЛЕНИЕ");fld(d.add_paragraph(),'TOC \\o "1-2" \\h \\z \\u')
 d.add_page_break();pageheading(d,"ВВЕДЕНИЕ")
 for term in ["Актуальность","Объект","Предмет","Цель","Задачи","Методы","Научная новизна","Практическая значимость","Структура работы"]:
  p=d.add_paragraph();p.add_run(term+": ").bold=True;p.add_run("[Заполнить по проверенным источникам, коду и экспериментам.]")
 for index,(title,sections) in enumerate(CHAPTERS,1):
  if chapter is not None and index!=chapter:continue
  d.add_page_break();pageheading(d,title)
  for n,s in enumerate(sections.split("|"),1):
   d.add_paragraph(f"{index}.{n} {s}",style="Heading 2")
   d.add_paragraph("[Текст раздела. Проверить первоисточник, указать цитирование в квадратных скобках [1], [2, с. 15]. Не выдумывать таблицы и результаты.]")
 d.add_page_break();pageheading(d,"ЗАКЛЮЧЕНИЕ");d.add_paragraph("[Заключение — только после проверки результатов.]")
 d.add_page_break();pageheading(d,"СПИСОК ЛИТЕРАТУРЫ");d.add_paragraph("[Только проверенные записи, с оформлением по согласованному ГОСТ.]")
 d.add_page_break();pageheading(d,"ПРИЛОЖЕНИЕ А");d.add_paragraph("[Листинги, протоколы и графики; при необходимости справка об использовании ИИ.]")
 path.parent.mkdir(parents=True,exist_ok=True);d.save(path)
def main():
 out=Path("05_Thesis/Templates");out.mkdir(parents=True,exist_ok=True)
 create(out/"WaveletBC7_VKR_Master_Template_RU.docx")
 for i in range(1,6):create(out/f"WaveletBC7_Chapter_{i}_Template_RU.docx",i)
 print("Generated 6 VKR templates; Times New Roman 14; 1.5; 3/1.5/2/2 cm; chapter-page breaks")
if __name__=="__main__":main()
