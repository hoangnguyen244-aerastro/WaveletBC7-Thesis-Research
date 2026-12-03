"""Regenerate Excel workbook from the canonical research CSV, using Python stdlib.

The canonical bibliographic source is 01_Literature/references.csv.
Generated workbook is a convenience view, never an independent bibliography database.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "01_Literature" / "WaveletBC7_Literature_Matrix.xlsx"
with (ROOT / "01_Literature" / "references.csv").open(newline="", encoding="utf-8-sig") as f:
    source = list(csv.DictReader(f))

REF_COLUMNS = ["Reference_ID", "Authors", "Title", "Year", "Language", "Publication",
               "DOI", "URL", "Topic", "Thesis_Chapters", "Verification_Status",
               "EDN", "Reading_Status", "Notes", "PDF_URL", "Folder_Path", "Local_PDF_Path", "Access_Type", "License_Notes", "Source_Checked_On"]
sheets = [
    ("00_Dashboard", [
        ["WAVELET-BC7 — SCIENTIFIC REFERENCE DASHBOARD", ""],
        ["Canonical data", "01_Literature/references.csv"],
        ["Registered source candidates", str(len(source))],
        ["Publisher links known", str(sum(r["Verification_Status"]=="publisher_link_known" for r in source))],
        ["Fully verified", str(sum(r["Verification_Status"]=="verified_full" for r in source))],
        ["Needs verification", str(sum(r["Verification_Status"]=="candidate_needs_verification" for r in source))],
        ["PDF archived locally", str(sum(bool(r.get("Local_PDF_Path")) for r in source))],
        ["IMPORTANT", "Candidate rows are not approved thesis citations."],
        ["Library index", "01_Literature/READ_ME_FIRST.md"],
        ["Research evidence", "See 04_Experiments/V3_Results/EVIDENCE_INDEX.md"],
    ]),
    ("01_References", [REF_COLUMNS] + [[r.get(k, "") for k in REF_COLUMNS] for r in source]),
    ("02_Literature_Review", [["Reference_ID", "Problem", "Method", "Findings", "Limitations",
                              "Thesis Use", "Page", "Notes"]] +
                              [[r["Reference_ID"], "", "", "", "", "", "", ""] for r in source]),
    ("03_Mathematical_Models", [
        ["Model_ID","Definition","References","Theory_File","Code_Path","Status"],
        ["MATH-001","One-level Haar DWT","EN-002;EN-014","02_Theory/wavelet_theory.md","src/wavelet.py","Implemented"],
        ["MATH-002","Soft threshold","EN-004","02_Theory/wavelet_theory.md","src/wavelet.py","Implemented"],
        ["MATH-003","Edge-adaptive threshold","EN-003 (comparison only)","02_Theory/wavelet_theory.md","src/wavelet.py","Implemented; not BayesShrink"],
        ["MATH-004","PSNR / SSIM","EN-005","02_Theory/README.md","src/metrics.py","Implemented"],
        ["MATH-005","Error decomposition identity","EN-011 (background)","02_Theory/README.md","Proposed","Unmeasured"],
    ]),
    ("04_Algorithms", [
        ["Algorithm_ID","Name","Reference_ID","Source_Path","Status"],
        ["ALG-001","Baseline BC7","TECH-001;TECH-003","src/wavelet_bc7/codec.py","Implemented"],
        ["ALG-002","Fixed Haar threshold","EN-002;EN-004","src/wavelet.py","Implemented"],
        ["ALG-003","Sobel adaptive Haar","EN-002;EN-004","src/wavelet.py","Implemented"],
        ["ALG-004","Paired comparison bootstrap","EN-008;EN-009","src/wavelet_bc7/analysis.py","Implemented"],
        ["ALG-005","Texture feature post-hoc","EN-007","04_Experiments/Texture_Features","Proposed"],
    ]),
    ("05_Experiments", [
        ["Experiment_ID","Experiment","Evidence_Status","Link_or_Run","Repository"],
        ["EXP-001","Dataset / RGB-only audit","Code and audit present","04_Experiments/README.md","Source repo"],
        ["EXP-002","V3 validation (24x9)","CSV audit pending","44264613921","Source repo"],
        ["EXP-003","V3 held-out (24x3)","CSV audit pending","44277231913","Source repo"],
        ["EXP-004","Error decomposition","Proposed","04_Experiments/Error_Decomposition","Thesis repo"],
        ["EXP-005","Wavelet energy","Proposed","04_Experiments/Wavelet_Energy","Thesis repo"],
        ["EXP-006","Texture features","Proposed","04_Experiments/Texture_Features","Thesis repo"],
        ["EXP-007","Edge preservation","Proposed","04_Experiments/Edge_Preservation","Thesis repo"],
    ]),
    ("06_Thesis_Mapping", [
        ["Thesis_Section","Research_Function","Key_References","Workspace","Status"],
        ["Chapter 1","BC7, related work","EN-001;EN-006;TECH-001;RU-001","01_Literature","Draft"],
        ["Chapter 2","DWT and metrics","EN-002;EN-004;EN-005;EN-014","02_Theory","Draft"],
        ["Chapter 3","Adaptive algorithm and errors","EN-002;EN-003;EN-004;EN-011","03_Algorithms","Draft"],
        ["Chapter 4","Implementation and experiment design","TECH-003;EN-008;EN-019","04_Experiments","Draft"],
        ["Chapter 5","Statistical interpretation","EN-005;EN-008;EN-010","04_Experiments/V3_Results","CSV audit pending"],
    ]),
    ("07_Bibliography_GOST", [["Reference_ID","Verified_GOST_Entry","Source_URL","Check_Status"]] +
        [[r["Reference_ID"], "", r["URL"], "NOT VERIFIED — do not cite yet"] for r in source]),
]

def column(n):
    s = ""
    while n:
        n, m = divmod(n-1, 26)
        s = chr(65+m) + s
    return s

def cell_xml(v, addr, style):
    if v is None or v == "":
        return ""
    tag = "s" if style == 1 else "s"
    txt = escape(str(v), {'"': '&quot;'})
    return f'<c r="{addr}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{txt}</t></is></c>'

def worksheet_xml(rows, dashboard=False):
    nr, nc = len(rows), max(map(len, rows))
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
           '<sheetViews><sheetView workbookViewId="0">',
           '<pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/>',
           '</sheetView></sheetViews>',
           '<sheetFormatPr defaultRowHeight="19"/>',
           '<cols>']
    for i in range(1, nc+1):
        width = 46 if (dashboard and i==2) or (not dashboard and i in (3,8)) else 25
        out.append(f'<col min="{i}" max="{i}" width="{width}" customWidth="1"/>')
    out.append('</cols><sheetData>')
    for i, row in enumerate(rows,1):
        out.append(f'<row r="{i}" ht="{31 if i == 1 else 19}" customHeight="1">')
        for j, v in enumerate(row,1):
            out.append(cell_xml(v, f"{column(j)}{i}", 1 if i==1 else 0))
        out.append('</row>')
    out.append('</sheetData>')
    if not dashboard:
        out.append(f'<autoFilter ref="A1:{column(nc)}{nr}"/>')
    out.append('</worksheet>')
    return "".join(out)

def content_types():
    overrides = [
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
    ]
    overrides += [f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1,len(sheets)+1)]
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            + "".join(overrides) + '</Types>')

def main():
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(OUT, "w", ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", content_types())
        z.writestr("_rels/.rels",
            '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
            '</Relationships>')
        tabs = ''.join(f'<sheet name="{escape(name)}" sheetId="{i}" r:id="rId{i}"/>' for i,(name,_) in enumerate(sheets,1))
        z.writestr("xl/workbook.xml",
            '<?xml version="1.0" encoding="UTF-8"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            '<sheets>'+tabs+'</sheets></workbook>')
        relations = ''.join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1,len(sheets)+1))
        relations += f'<Relationship Id="rId{len(sheets)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        z.writestr("xl/_rels/workbook.xml.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+relations+'</Relationships>')
        z.writestr("xl/styles.xml",
            '<?xml version="1.0" encoding="UTF-8"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<fonts count="2"><font><sz val="10"/><name val="Aptos"/></font><font><b/><sz val="10"/><color rgb="FFFFFFFF"/><name val="Aptos"/></font></fonts>'
            '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF183153"/><bgColor indexed="64"/></patternFill></fill></fills>'
            '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            '<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
            '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1"/></cellXfs>'
            '</styleSheet>')
        for i, (name, data) in enumerate(sheets,1):
            z.writestr(f"xl/worksheets/sheet{i}.xml", worksheet_xml(data, dashboard=name=="00_Dashboard"))
    print(f"Generated {OUT}: {len(sheets)} sheets, {len(source)} references")

if __name__ == "__main__":
    main()
