## 📊 Kết quả mới nhất: AWG v2 trên 72 train textures (đã kiểm toán)

[**XEM BIỂU ĐỒ PARETO**](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/pareto_quality_time.png) · [**XEM BIỂU ĐỒ NGÂN SÁCH**](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/gain_vs_upgrade_budget.png) · [Báo cáo Nga](../04_Experiments/AWG_V2/RESULTS_TRAIN72_RU.md) · [Ba chế độ chọn trên train](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/configs/awg_v2_pareto_profiles.json).

**Kết quả:** error-only 25% khối đạt 44,747 dB/168,08 ms so với full BC7 45,164 dB/510,91 ms; các biến thể Haar Wavelet đã kiểm tra chưa có lợi thế riêng. Chưa phải test độc lập và không có hiệu quả giảm VRAM.

---

# 📖 Диссертация Wavelet–BC7 · Bản thảo học thuật mới (05.12.2026)

**Tên đăng ký giữ nguyên:** ИССЛЕДОВАНИЕ ВЛИЯНИЯ АДАПТИВНОЙ ВЕЙВЛЕТ-ПРЕДОБРАБОТКИ НА КАЧЕСТВО БЛОЧНОГО СЖАТИЯ ТЕКСТУР BC7

> Bản thảo sau rà soát hướng thuật toán mới, **không phụ thuộc mã nguồn V3**. Chưa phải luận văn cuối cùng hoặc sáng chế được chứng nhận.

## Mở từng chương tiếng Nga

- [ВВЕДЕНИЕ — Mục tiêu nghiên cứu thuật toán lai Wavelet–BC7](Introduction/DRAFT_RU.md)
- [ГЛАВА 1 — Tổng quan, prior art, QuickBC7 (2026), BC7 cố định 8 bpp](Chapter_01/DRAFT_RU.md)
- [ГЛАВА 2 — Lý thuyết DWT, rate–distortion–time, mô hình sai số](Chapter_02/DRAFT_RU.md)
- [ГЛАВА 3 — Giả thuyết thuật toán thích nghi mới, lựa chọn khối](Chapter_03/DRAFT_RU.md)
- [ГЛАВА 4 — Kiến trúc dự kiến và protocol benchmark PC](Chapter_04/DRAFT_RU.md)
- [ГЛАВА 5 — Khung kiểm nghiệm, Pareto, ablation và kết quả chưa có](Chapter_05/DRAFT_RU.md)
- [Đề cương năm chương đang chờ giảng viên phê duyệt](Outline/OUTLINE_RU.md)

## Tài liệu nghiên cứu hỗ trợ

- [Kiểm toán học thuật và lý do đổi định hướng](SCIENTIFIC_AUDIT_AND_RESEARCH_DIRECTION_RU.md)
- [Lý thuyết và giả thuyết thuật toán](../02_Theory/NEW_ALGORITHM_HYPOTHESIS_RU.md)
- [Chương thực nghiệm: benchmark PC](../04_Experiments/V4_BENCHMARK_PROTOCOL_RU.md)
- [Prior art khoa học và bằng sáng chế](../01_Literature/Patent_Landscape/PRIOR_ART_RU.md)
- [Thư viện khoa học với DOI](../01_Literature/READ_ME_FIRST.md)
- [Mẫu Word VKR và yêu cầu Памятка](Templates/FORMAT_REQUIREMENTS_FROM_PAMYATKA.md)
- [Tải bản Word tổng hợp sau cập nhật](Word_Drafts/WaveletBC7_Working_Manuscript_RU.docx)

## Giữ nguyên bằng chứng thí nghiệm V3

- [Lưu trữ bản thảo cũ trước cải tiến](Archive/V3_2026-12-05/)
- [Đối chiếu toán học riêng theo mã V3](../02_Theory/CODE_VERIFIED_MATHEMATICAL_ANALYSIS_RU.md)
- [Mục lục evidence của V3](../04_Experiments/V3_Results/EVIDENCE_INDEX.md)

**Không được trình bày V4 đã hoàn thành**: chưa triển khai code mới, chưa có benchmark V4, chưa chứng minh patent novelty, chưa đạt 100×. Mọi con số trong Chương 5 được giữ trống đến khi kiểm toán thực nghiệm.

## Vấn đề bảo mật quan trọng

Repository hiện Public; trước khi viết thêm chi tiết có thể đăng ký sáng chế phải xử lý chiến lược nộp đơn và quyền công bố cùng chuyên gia. Việc chuyển sang Private không đảo ngược tình trạng công khai đã xảy ra.


## Новые реальные шаги разработки AWG-BC7

- [Строгая математическая спецификация AWG v0](Chapter_03/DRAFT_RU.md#39-проверяемый-программный-прототип-awg-bc7-v0-реализован-не-патентно-новый).
- [Синтетический pilot на Windows + протокол](../04_Experiments/AWG_V0/PROTOCOL_RU.md).
- [Реестр CI и экспериментальных доказательств](../04_Experiments/AWG_V0/EVIDENCE_INDEX.md).
- [Исходный Python код AWG v0](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/src/awg_bc7/core.py).

Код v0 **реализован**, но это демонстрация базовой схемы выбора BC7-блоков. Он не подтверждает ускорение/уменьшение размера/патентную новизну. Новые PC-бенчмарки и более сильный кодер необходимы отдельно.

- [📊 **AWG v0: đã có kết quả chạy Windows kiểm chứng (synthetic-only)**](../04_Experiments/AWG_V0/SYNTHETIC_2026-12-05_REPORT_RU.md)

- [📊 Kiểm thử AWG trên 6 texture train và bằng chứng SHA256](../04_Experiments/AWG_V0/TRAIN_CROP_2026-12-05_REPORT_RU.md)


## AWG v1 · Native encoder 1024×1024

- [Научный протокол benchmark всех 120 исходных текстур](../04_Experiments/AWG_V1/PROTOCOL_120_RU.md)
- [План абляционных сравнений без логической подмены эффектов Wavelet и fast codec](../04_Experiments/AWG_V1/ABLATION_PLAN_RU.md)
- [Исходный C++ block-level encoder](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/native/awg_v1/awg_block.cpp)
- [Windows crosscheck с Microsoft DirectXTex — успешен](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/47479593682)

Замеры проводятся на GitHub-hosted CPU. Возможные отличия от пользовательского ПК, авторская лицензия bc7enc и отсутствие подтверждённой patent novelty отмечены в протоколе.


## Kết quả AWG v1 trên toàn bộ 120 textures 1024×1024

- [📊 Báo cáo khoa học tiếng Nga — kết luận và số liệu đã kiểm toán](../04_Experiments/AWG_V1/RESULTS_120_RU.md)
- [📥 CSV 480 dòng và SHA256 đầy đủ](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v1_120)
- [📕 Chương 5 cập nhật kết quả v1](Chapter_05/DRAFT_RU.md)

**Tình trạng:** v1 chạy được và compatible BC7. Theo dữ liệu đo, `wavelet_fast` giảm chất lượng mạnh và kém `fast_plain` cả PSNR và tốc độ; `routed_exact` chỉ tăng ~0,007 dB PSNR trong khi chạy chậm hơn. Kết quả không chứng minh tính mới sáng chế hay độ hiệu quả trên GPU.


## AWG v1b: tác động của tiền xử lý Wavelet đã được tách riêng trên train

[📊 Báo cáo kiểm thử ablation 72 ảnh full-resolution](../04_Experiments/AWG_V1/ABLATION_TRAIN72_RU.md) · [360 dòng CSV](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v1b_train72/raw_results_train72.csv).

So sánh cùng chính sách BC7 fast/full cho thấy **soft-threshold làm giảm PSNR trung bình 6,3211 dB** trên 72 train texture và tăng chi phí mã hóa. Đây là kết quả phát triển mang tính phủ định đối với công thức hiện tại; không gọi là kiểm thử độc lập.


## Windows PC / MSVC — kiểm thử chạy được

- [PowerShell chạy benchmark AWG-BC7 tại PC Windows](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/scripts/run_awg_v1_windows.ps1)
- [CI Windows đã compile và đo thành công một ảnh Brick 1024×1024](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/47480476926)
- [CSV, provenance và SHA256 từ Windows đã lưu lâu dài](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v1b_windows_smoke)

Đây chỉ là kiểm thử phần mềm Windows với 1 ảnh, không cộng gộp thời gian Windows với Ubuntu.


## AWG v2: ngân sách mã hóa BC7 và so sánh Pareto

- [Giao thức nghiên cứu tiếng Nga, công thức toán và 13 phương án](../04_Experiments/AWG_V2/PROTOCOL_PARETO_RU.md)
- [C++ native encoder AWG v2](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/native/awg_v2/awg_block_v2.cpp)
- [Workflow nghiên cứu 72 train × 13 cách chọn khối](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/workflows/awg-v2-train-pareto.yml)

V2 bảo tồn pixel gốc, phân phối ngân sách mã hóa khối theo Wavelet hoặc các đối chứng sai số/phương sai/ngẫu nhiên. Chỉ khi benchmark xác minh được mới chọn phiên bản Pareto phù hợp.


## 🔬 AWG v2 — результаты 72×13 (проверены)

**[📊 Báo cáo AWG v2 tiếng Nga: 936 phép đo và Pareto](../04_Experiments/AWG_V2/RESULTS_TRAIN72_RU.md)** · **[📂 Dữ liệu gốc CSV và SHA256](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v2_train72)**.

Tập 72 ảnh TRAIN 1024×1024. Phương pháp error-only chọn đúng 25% khối đạt 44,747 dB/168,08 ms so với full BC7 45,164 dB/510,91 ms. Các biến thể Wavelet hiện tại không thuộc đường biên Pareto; đây là kết quả âm tính quan trọng đối với giả thuyết Wavelet.
