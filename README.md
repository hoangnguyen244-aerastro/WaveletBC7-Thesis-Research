## 📖 TIẾP TỤC LUẬN VĂN / ЧИТАТЬ ДИССЕРТАЦИЮ

- **[📄 BẢN WORD TIẾNG NGA: mở bản thảo năm chương](05_Thesis/Word_Drafts/WaveletBC7_Working_Manuscript_RU.docx)** — có liên kết DOI; chưa phải bản luận văn hoàn chỉnh được duyệt.
- **[📖 ĐỌC TỪNG CHƯƠNG / ВВЕДЕНИЕ + ГЛАВЫ 1–5](05_Thesis/README.md)** — đọc trực tiếp trên GitHub.
- **[📚 THƯ VIỆN KHOA HỌC: 91 bản ghi học thuật được sàng lọc sơ bộ](01_Literature/READ_ME_FIRST.md)** — phân thư mục theo chủ đề, DOI và nguồn toàn văn khi có quyền truy cập.
- **[📊 MA TRẬN EXCEL](01_Literature/WaveletBC7_Literature_Matrix.xlsx)** — cập nhật từ CSV bằng GitHub Actions.
- **[🧮 CÔNG THỨC ĐỐI CHIẾU VỚI MÃ PYTHON](02_Theory/CODE_VERIFIED_MATHEMATICAL_ANALYSIS_RU.md)** — tránh viết sai thuật toán thực tế.

**Tình trạng:** 91 bản ghi học thuật đang hoạt động (không đồng nghĩa 91 bài đã đọc toàn văn), 4 nguồn kỹ thuật, 5 PDF lưu hợp lệ, 8 bản ghi trùng/ngoài phạm vi đã loại. Tám ghi chú nghiên cứu đã viết (một số dựa trên abstract/metadata, không phải toàn văn); các chương là bản thảo nghiên cứu, chưa hoàn tất luận văn.

---

## 🔎 TÀI LIỆU & MẪU LUẬN VĂN — mở trực tiếp / открыть

- **[📚 THƯ VIỆN KHOA HỌC: tìm tên, DOI, PDF, tiếng Nga/Anh](01_Literature/READ_ME_FIRST.md)** — theo từng thư mục chủ đề, dùng được trên điện thoại.
- **[📗 MA TRẬN EXCEL: 31 mục, đường dẫn và tình trạng PDF](01_Literature/WaveletBC7_Literature_Matrix.xlsx)**.
- **[📝 MẪU WORD VКР TỔNG HỢP — đủ năm chương](05_Thesis/Templates/WaveletBC7_VKR_Master_Template_RU.docx)**.
- **[📄 NĂM FILE MẪU WORD CHO TỪNG CHƯƠNG](05_Thesis/Templates/FORMAT_REQUIREMENTS_FROM_PAMYATKA.md)**.
- **[🧾 QUY CÁCH theo Pamyatka gốc](05_Thesis/Templates/FORMAT_REQUIREMENTS_FROM_PAMYATKA.md)**.
- **[🔐 Quyền sử dụng và checksum PDF](01_Literature/PDF_ARCHIVE_MANIFEST.json)**.

**Không có nội dung luận văn hoặc số liệu thí nghiệm được bịa.** Một số tài liệu là ứng viên chưa kiểm chứng; PDF có bản quyền không được tự ý tái phân phối.

---

# 📖 READ THE THESIS / ĐỌC LUẬN VĂN / ЧИТАТЬ ДИССЕРТАЦИЮ

**[👉 Open the electronic thesis reader — Trang đọc luận văn / Электронная книга](https://hoangnguyen244-aerastro.github.io/WaveletBC7-Thesis-Research/)**

If that address is not active yet: GitHub repository **Settings → Pages → Deploy from a branch → main → /docs → Save**. The reader includes a clickable table of contents, numbered page turns, search, references and figure/table navigation. **It is a scientific draft, not a fully written or approved thesis.** The site is public; do not put private content in the published docs.

---

# WaveletBC7 — Thesis Research Workspace

**Registered thesis title (do not change):**

> ИССЛЕДОВАНИЕ ВЛИЯНИЯ АДАПТИВНОЙ ВЕЙВЛЕТ-ПРЕДОБРАБОТКИ НА КАЧЕСТВО БЛОЧНОГО СЖАТИЯ ТЕКСТУР BC7

Master's research workspace for scientific literature, mathematical models, experimental evidence, drafts and supervisor feedback. Academic drafts are written in Russian; workflow notes may be bilingual (Vietnamese/Russian/English).

## Two-repository policy

| Repository | Purpose |
| --- | --- |
| [WaveletBC7-Texture-Compression](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression) | Source code, original textures, experiment scripts, workflows, original evidence |
| **WaveletBC7-Thesis-Research** (this repo) | Reference matrix, research design, provenance pointers, thesis drafts, supervisor feedback |

**Do not copy the full dataset, `texconv.exe`, or raw generated textures here.** Keep one source of truth for experimental inputs and code.

## Research source baseline

- Code branch: [`experiment/v3-independent-split-validation`](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/experiment/v3-independent-split-validation)
- Frozen code commit at workspace initialization: `565ec67ec80e1a34c68f65a6deb48647ca1d1365`
- [Validation workflow run 44264613921](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/44264613921)
- [Held-out test workflow run 44277231913](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/44277231913)

The original 120 albedo textures are divided by deterministic material-stratified split into 72 train, 24 validation, 24 test. The 72 train images were **reserved**, not fitted on in V3. Validation and held-out test are distinct. All numerical claims must be rebuilt from original result CSV files and independently checked before use in the thesis.

## Folder map

- `01_Literature/` — source register, Excel matrix, reading notes, metadata verification
- `02_Theory/` — wavelet mathematics, compression model, error analysis
- `03_Algorithms/` — code-to-theory traceability and pseudocode notes
- `04_Experiments/` — experimental protocol, source run pointers, proposed follow-up analyses
- `05_Thesis/` — locked title, proposed five-chapter outline and draft placeholders
- `06_Bibliography/` — verified bibliography export instructions and GOST checklist
- `07_Supervisor_Feedback/` — approval history and decisions (do not upload private messages)
- `08_Defense/` — slide and presentation planning
- `tools/` — helper scripts for CSV checks and traceability

## Reference reliability

`01_Literature/references.csv` is the canonical, diff-friendly research register. Every row has an explicit verification status. **Candidate entries are not verified citations**. Do not copy metadata into the thesis bibliography until checked against publisher or library records. eLIBRARY.RU EDN is never invented.

See [START_HERE.md](START_HERE.md) for workflow and [RESEARCH_STATUS.md](RESEARCH_STATUS.md) for what has and has not been proven.

## Visibility / copyright

**This repository is currently PUBLIC (verified 2026-12-03).** Avoid uploading unpublished personal information, supervisor correspondence, copyrighted PDFs, or private documents. GitHub connection does not provide repository privacy administration here; change repository visibility yourself in GitHub Settings if desired.

No experiments are executed by this organizational repository automatically.
