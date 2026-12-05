"""Regenerate browse-friendly bibliography cards and folder indexes from canonical CSV.

No network calls, DOI fabrication or pdf copying. All status labels are preserved.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/"01_Literature"
SRC=LIB/"references.csv"
with SRC.open(newline="",encoding="utf-8-sig") as f:rows=list(csv.DictReader(f))
active=[r for r in rows if r["Verification_Status"]!="excluded"]
groups=defaultdict(list)
for r in active:groups[r["Folder_Path"]].append(r)
scholarly=[r for r in active if not r["Reference_ID"].startswith("TECH-")]
tech=[r for r in active if r["Reference_ID"].startswith("TECH-")]
archived=[r for r in active if r.get("Local_PDF_Path") and (ROOT/r["Local_PDF_Path"]).is_file()]
verified=[r for r in active if r["Verification_Status"]=="verified_full"]
for folder,items in groups.items():
 d=ROOT/folder;d.mkdir(parents=True,exist_ok=True)
 lines=[f"# 📚 {d.name.replace('_',' ')}", "", "[← Thư viện chính](../../READ_ME_FIRST.md) · [📗 Excel](../../WaveletBC7_Literature_Matrix.xlsx)","",
 "Click vào tên tài liệu để đọc trang thông tin; DOI là link nhà xuất bản. **Không có nghĩa mọi bài đã được đọc toàn văn.**", "",
 "| Mã | Tài liệu | Năm | DOI/nguồn | PDF | Tình trạng |","|---|---|---:|---|---|---|"]
 for r in sorted(items,key=lambda x:x["Reference_ID"]):
  doi=r.get("DOI","")
  link=f"[DOI](https://doi.org/{doi})" if doi else (f"[Nguồn]({r['URL']})" if r.get("URL") else "Chưa xác minh")
  pdf=f"[PDF lưu ở GitHub]({r['Reference_ID']}.pdf)" if r in archived else f"[PDF ngoài]({r['PDF_URL']})" if r.get("PDF_URL") else "—"
  title=r["Title"].replace("|","/")
  lines.append(f"| {r['Reference_ID']} | [{title}]({r['Reference_ID']}.md) | {r['Year'] or '—'} | {link} | {pdf} | {r['Verification_Status']} |")
  body=[f"# {r['Title']}", "",f"**{r['Authors']} ({r['Year'] or 'năm chưa xác minh'})**",f"*{r['Publication']}*","",
  f"**Mã:** \`{r['Reference_ID']}\`  ","",
  f"- [DOI / publisher]({r['URL']})" if r.get("URL") else "- DOI/source: chưa xác minh",
  f"- [PDF nguồn]({r['PDF_URL']})" if r.get("PDF_URL") else "- PDF nguồn: chưa xác minh",
  f"- [📥 PDF trên GitHub]({r['Reference_ID']}.pdf)" if r in archived else "- PDF local: chưa lưu vì quyền tái phân phối hoặc tải chưa xác minh",
  f"- **Chương:** {r.get('Thesis_Chapters','')}; chủ đề: {r.get('Topic','')}",
  f"- **Tình trạng:** {r['Verification_Status']}; tình trạng đọc: {r.get('Reading_Status','')}",
  f"- **Giấy phép:** {r.get('License_Notes') or 'Chưa kiểm tra quyền lưu PDF'}",
  "", "## Cách dùng trong luận văn","",
  "Chỉ trích dẫn kết luận sau khi đọc toàn văn, kiểm tra công thức/trang và đối chiếu nghiên cứu của tác giả với Wavelet–BC7.",
  "", "[← Danh mục nhóm](README.md) · [← Trang thư viện](../../READ_ME_FIRST.md)"]
  (d/(r["Reference_ID"]+".md")).write_text("\n".join(body)+"\n",encoding="utf-8")
 (d/"README.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
overview=["# 📚 Thư viện khoa học — Wavelet–BC7","",
f"**{len(scholarly)} tài liệu học thuật đang hoạt động**, {len(tech)} nguồn kỹ thuật, {len(archived)} PDF được lưu, {len(rows)-len(active)} bản ghi loại khỏi bibliograpy vì trùng/ngoài phạm vi.",
"", "**Lưu ý:** Con số tài liệu học thuật là *số bản ghi liên quan được chọn lọc sơ bộ*, không phải số bài đã đọc sâu hay đã kiểm tra đủ nội dung. Các trạng thái \`crossref_metadata_screened\` chỉ có nghĩa DOI/title/venue do Crossref cung cấp.",
"", "## Mở từng thư mục theo chủ đề",""]
for folder,items in sorted(groups.items()):
 rel=(ROOT/folder).relative_to(LIB)
 overview.append(f"- [📂 {str(rel).replace('_',' ')} — {len(items)} bài]({rel.as_posix()}/README.md)")
overview += ["","## Mở nhanh","",
"- [📗 Ma trận Excel — tất cả DOI, PDF, folder](WaveletBC7_Literature_Matrix.xlsx)",
"- [📝 Danh mục CSV nguồn dữ liệu](references.csv)",
"- [📖 Ghi chú đọc sâu 5 công trình nền tảng](Reading_Notes/)",
"- [🧮 Phân tích công thức và mã Python V3](../02_Theory/CODE_VERIFIED_MATHEMATICAL_ANALYSIS_RU.md)",
"- [📝 Bản thảo luận văn 5 chương](../05_Thesis/Outline/OUTLINE_RU.md)",
"- [🧾 Hồ sơ PDF CC BY và SHA256](PDF_ARCHIVE_MANIFEST.json)",
"- [📋 Kiểm toán Crossref](CROSSREF_DISCOVERY_AUDIT.json)",
"- [📋 Kiểm toán DOI sách kinh điển](CURATED_DOI_AUDIT.json)",
"",f"**Số nguồn được xác minh đầy đủ và đọc: {len(verified)} theo nhãn verified_full.** Chưa nâng nhãn này hàng loạt vì DOI xác thực không đồng nghĩa đã đọc bài.",
"","## Cách cập nhật","",
"Chỉ chỉnh \`references.csv\` để không mất dữ liệu. GitHub Actions tạo lại các trang chỉ mục và file Excel khi CSV thay đổi.",
"", "## Русские источники","",
"Литература на русском языке размещена в папке \`Russian/\`. Если нет авторитетной ссылки eLIBRARY.RU/EDN, номер EDN не указывается. Не следует автоматически считать русскоязычными работы англоязычных авторов из российских вузов."
]
(LIB/"READ_ME_FIRST.md").write_text("\n".join(overview)+"\n",encoding="utf-8")
print("Reading room regenerated: active scholarly",len(scholarly),"groups",len(groups),"pdfs",len(archived))
