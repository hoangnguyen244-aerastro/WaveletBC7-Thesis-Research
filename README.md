## 📊 AWG-BC7 v2: kết quả đo Pareto dễ xem

- **[📈 Đồ thị PSNR vs thời gian mã hóa trên tập train](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/pareto_quality_time.png)**
- **[📈 Đồ thị chất lượng khi thử 10%, 25%, 50% số khối](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/gain_vs_upgrade_budget.png)**
- **[📘 Báo cáo tiếng Nga: 936 lượt đo và kết luận nghiên cứu](04_Experiments/AWG_V2/RESULTS_TRAIN72_RU.md)**
- **[📄 Bản luận văn Word đã cập nhật Chương 5](05_Thesis/Word_Drafts/WaveletBC7_Working_Manuscript_RU.docx)**

Theo dữ liệu 72 train ảnh gốc, `upgrade_error_25` là phương án cân bằng tốt nhất trong các ứng viên đã thử nếu chấp nhận mất tối đa 0,5 dB PSNR trung bình. Nó **không sử dụng Wavelet**, và việc lựa chọn trên train không chứng minh tính mới hay khả năng vượt trội với những BC7 encoder khác.

---

## 🔬 AWG-BC7 v2: đánh giá 936 lượt trên 72 texture TRAIN 1024×1024

- [**📊 Đọc báo cáo v2 tiếng Nga — kết luận và Pareto**](04_Experiments/AWG_V2/RESULTS_TRAIN72_RU.md)
- [**📥 CSV 936 dòng, kiểm toán SHA256 và cấu hình thí nghiệm**](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v2_train72)
- [**📘 Chương 5 cập nhật kết quả v2**](05_Thesis/Chapter_05/DRAFT_RU.md)

Trên TRAIN, phương án **error-only + 25% BC7 refinement** đạt ~44,747 dB và 168,08 ms so với full baseline ~45,164 dB và 510,91 ms; không có Wavelet-scored method nào vượt đường biên Pareto. Đây là lựa chọn tạm thời theo ngân sách chất lượng, **chưa phải test độc lập và không chứng minh tính mới sáng chế**.

---

## 🔬 ĐÃ CHẠY AWG-BC7 — kết quả BC7 thực tế có thể kiểm chứng

- **[📊 Báo cáo AWG trên 6 nhóm texture TRAIN (tiếng Nga)](04_Experiments/AWG_V0/TRAIN_CROP_2026-12-05_REPORT_RU.md)**
- **[📊 Báo cáo AWG trên 4 ảnh tổng hợp (tiếng Nga)](04_Experiments/AWG_V0/SYNTHETIC_2026-12-05_REPORT_RU.md)**
- **[🧪 Bằng chứng thô CSV, DDS, PNG và SHA256](04_Experiments/AWG_V0/EVIDENCE_INDEX.md)**
- **[📘 Chương 5 cập nhật số liệu đã kiểm toán](05_Thesis/Chapter_05/DRAFT_RU.md)**

**Lưu ý:** Đây là hai lượt kiểm tra kỹ thuật, không phải benchmark độc lập hoặc chứng minh tăng tốc. BC7 vẫn 8 bpp. Các kết quả và giới hạn đều được ghi rõ trong nguồn.

---

# WaveletBC7 — Thesis Research · Магистерская диссертация

**Официальная зарегистрированная тема (не изменять):**  
**ИССЛЕДОВАНИЕ ВЛИЯНИЯ АДАПТИВНОЙ ВЕЙВЛЕТ-ПРЕДОБРАБОТКИ НА КАЧЕСТВО БЛОЧНОГО СЖАТИЯ ТЕКСТУР BC7**

## 🛑 Patent/IP warning — Chú ý quyền sáng chế

**Repository đang PUBLIC** (kiểm tra 05.12.2026). Công bố chi tiết kỹ thuật trước khi nộp đơn có thể ảnh hưởng đến tính mới tại nhiều nước. Nếu muốn xem xét đăng ký sáng chế: **Settings → General → Danger Zone → Change visibility → Private**, đồng thời tham khảo chuyên gia sở hữu trí tuệ. Việc chuyển chế độ sau này **không xóa** lịch sử đã từng công bố. Xem [WIPO: patent FAQs](https://www.wipo.int/en/web/patents/faq_patents).

## 📖 BẮT ĐẦU ĐỌC (chỉ một cú nhấp)

1. **[📄 Word — bản thảo luận văn tiếng Nga, năm chương](05_Thesis/Word_Drafts/WaveletBC7_Working_Manuscript_RU.docx)**
2. **[📚 Đọc từng chương trực tuyến, tài liệu và công thức](05_Thesis/README.md)**
3. **[📑 Đọc bản rà soát và định hướng học thuật mới](05_Thesis/SCIENTIFIC_AUDIT_AND_RESEARCH_DIRECTION_RU.md)**
4. **[📚 Thư viện 92 bản ghi học thuật + 6 nguồn kỹ thuật](01_Literature/READ_ME_FIRST.md)** — xem DOI, nguồn, giấy phép và tình trạng xác minh
5. **[📊 Ma trận Excel tài liệu](01_Literature/WaveletBC7_Literature_Matrix.xlsx)**
6. **[🔬 Kế hoạch benchmark trên PC](04_Experiments/V4_BENCHMARK_PROTOCOL_RU.md)**
7. **[📐 Mô hình toán học và thuật toán đề xuất](02_Theory/NEW_ALGORITHM_HYPOTHESIS_RU.md)** — nghiên cứu đề xuất, **chưa có kết quả kiểm thử V4**
8. **[⚖️ Sáng chế và prior art (đang khảo sát)](01_Literature/Patent_Landscape/PRIOR_ART_RU.md)**
9. **[📝 Mẫu Word theo Памятка](05_Thesis/Templates/FORMAT_REQUIREMENTS_FROM_PAMYATKA.md)**

**Trạng thái khoa học thực tế:** 92 bản ghi học thuật *được sàng lọc sơ bộ*, không phải 92 bài đã đọc sâu; các PDF trong repo chỉ gồm những file có quyền chia sẻ. Thiết kế V4 mới là giả thuyết và yêu cầu; chưa được thực nghiệm, chưa kiểm tra patent freedom-to-operate. V3 là thí nghiệm pilot lịch sử.

## Hai repository đảm nhiệm hai vai trò

| Repo | Vai trò |
|---|---|
| [WaveletBC7-Thesis-Research](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Thesis-Research) | Tài liệu, lý thuyết, prior art, bản thảo, benchmark protocol, hình/bảng |
| [WaveletBC7-Texture-Compression](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression) | Mã nguồn, 120 texture pilot, GitHub Actions và nguyên liệu tái lập |

## Bản thảo cũ và hướng nghiên cứu mới

**V3** chỉ là pilot trên một tập texture, có bản sao lưu [ở đây](05_Thesis/Archive/V3_2026-12-05/). Hướng **Wavelet-guided BC7 V4** được trình bày bằng câu hỏi nghiên cứu và benchmark độc lập, không bị ràng buộc vào mã V3. Tên đề tài không thay đổi.

Theo [Microsoft](https://learn.microsoft.com/en-us/windows/win32/direct3d11/bc7-format), BC7 là 128 bit/4×4 block (8 bpp): không thể giảm kích thước BC7-native 100× ở cùng resolution/mips. Tối ưu chất lượng và encode speed thuộc nhiệm vụ BC7-native; tối ưu disk storage với extra transcoding là nhiệm vụ khác.

## Quy trình xử lý nguồn và dữ liệu

- Metadata gốc: [references.csv](01_Literature/references.csv). Tự động đồng bộ sang Excel và chỉ mục theo từng thư mục khi commit.
- **Không sao chép PDF chưa rõ quyền tái phân phối** vào repository công khai.
- Trích dẫn trong Word cần kiểm tra đầy đủ metadata và đúng quy cách trường/ГОСТ.
- Không báo cáo số liệu hoặc đặc tính “cải thiện” của thuật toán mới trước benchmark.
- Mọi thí nghiệm phải lưu manifest, SHA256, encoder hash, CPU/GPU/memory profile và full raw CSV.

## Trang đọc kiểu sách

[📖 Electronic flipbook](https://hoangnguyen244-aerastro.github.io/WaveletBC7-Thesis-Research/) — nếu GitHub Pages đã được bật. **Bản trình đọc hiện có nội dung tổng quan V3 lịch sử**; các liên kết trên dẫn đến bản thảo nghiên cứu mới nhất. Khi chuyển repository sang Private, cần kiểm tra điều kiện truy cập/hiển thị GitHub Pages.

---

Dữ liệu và cấu trúc nghiên cứu tiếp tục phát triển; việc số lượng DOI đạt mục tiêu không thay thế yêu cầu **đọc, xác minh và trích dẫn** từng công trình phù hợp.