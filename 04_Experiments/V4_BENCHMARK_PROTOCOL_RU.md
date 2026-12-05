# Пререгистрируемый план сравнительных экспериментов: Wavelet-Guided BC7 V4

**Статус:** experimental design, **не исполненный benchmark**. Отдельно от архивных V3 validation/test. Цифры в этом файле — критерии и расчётные примеры, не полученные измерения.

## 1. Основные цели

Сформировать набор точек **Pareto quality–encoding time** при аппаратно совместимом BC7 формате, а в отдельном эксперименте — **quality–disk size–transcoding time** для внешнего контейнера. Не объединять эти эксперименты в одну таблицу «сжатие эффективнее» без определения единиц и условий.

## 2. Набор базовых методов

- `B0`: DirectXTex texconv (версии и параметры фиксируются), несколько quality пресетов CPU/GPU.
- `B1`: bc7enc / bc7enc16 (при совместимой сборке, версии/хеши фиксируются).
- `B2`: ispc_texcomp или etcpak, если сравнение реализуемо и проверено.
- `B3`: QuickBC7 2026 — опубликованный научный ориентир; включать численно только при получении сопоставимого работающего кодера/репликации; **не сравнивать** чужую цифру 2,23× с собственным timing как одинаковые условия.
- `H0`: Wavelet preprocessing (fixed) + такой же BC7 encoder.
- `H1`: adaptive wavelet preprocessing + BC7.
- `H2`: wavelet-feature-guided candidate routing с baseline safeguard.
- `H3`: H2 + accelerated candidate pruning (проверка компромисса quality–time).
- Отдельный `S`: KTX2/UASTC/Basis Universal/zstd или иной storage/transcode baseline, **не сравнивать напрямую disk bytes с VRAM BC7 payload**.

## 3. Данные и честное разделение

- 120 существующих 1024² текстур V3 — **пилот и regression tests**, не единственное доказательство V4.
- Добавить независимые наборы с лицензией на использование и происхождением: color/albedo, patterns, high-frequency fabric, brick, wood, gradient, flat colors; при использовании normal maps считать angular error и векторную нормализацию отдельно.
- Разделять train/tune/test **по происхождению текстуры / family / asset**, а не только по случайному filename; иначе near-duplicate leakage.
- Закрепить test один раз (hash manifest); не открывать test для отладки эвристики и выбора параметров.
- Метрики сообщать по каждому классу, независимой коллекции и в целом, с доверительными интервалами с учётом зависимостей.

## 4. Что измерять

| Метрика | Как определить и интерпретировать |
|---|---|
| PSNR_RGB(dB), MSE | по исходным RGB, одинаковый цветовой домен |
| SSIM/MS-SSIM | параметры версии и RGB/luma определены заранее |
| LPIPS | optional, отдельный perceptual measure, CPU/GPU pretrained checkpoint указан |
| Edge error | mask/gradient точно формализованы и фиксируются |
| CPU encode wall time | от получения входной текстуры до итогового DDS, с указанием I/O |
| Throughput MPixel/s | `HW / elapsed / 10⁶`, однопоточное/фиксированное n-threads |
| Peak RAM и GPU VRAM | отдельные показатели, используемое приложение и sampler/copy |
| GPU sampling latency/fps | измеряется при одной сцене, разрешении, количестве samplers и mips |
| GPU payload bytes | `16 ceil(W/4) ceil(H/4)` на один mip; у всех BC7 одинаков при тех же размерах |
| DDS bytes | payload плюс контейнерные поля; от файла PKZip/Zstd на диске отличаются |
| Disk/transmission bytes | для sidecar/supercompression, плюс метаданные/словарь |
| Transcode/download/load time | обязательны для supercompression |
| Energy (optional) | только при наличии валидного измерения мощности |

Одна метрика не может заменять несколько других. Нужно явно указывать **скорость кодирования** и **скорость GPU sampling** как разные вещи.

## 5. Равный бюджет сравнения

Тест качества на фиксированном времени и тест скорости при фиксированном качестве — отдельные режимы:
1. при заданном `T_max` максимизировать PSNR/SSIM (или минимизировать MSE);
2. при заданном `D_max` минимизировать total encode time;
3. строить полную Pareto front: исключать точки, которые хуже по всем критериям;
4. отдельно benchmark контейнера при ограничении `T_transcode,max`.

Результаты нельзя называть «быстрее и качественнее», если использовались разные пресеты, число потоков или кодировщики без контроля условий.

## 6. Статистика и абляции

Перепроверить независимость сплитов и hash источников. Выполнить многократные time trials с прогревом, медианой/квантилями, фиксированными потоками и power profile. Для качества — парный анализ и bootstrap по **независимым семействам** или hierarchical bootstrap при наличии нескольких изображений одного источника. До эксперимента зафиксировать primary metric/threshold и коррекцию при множественном тестировании.

Ablations: no-wavelet, Haar-vs-other basis, 1-vs-multi-level, no-edge, no-baseline fallback, no-RDO, no-pruning, feature-only, exact vs approximate distortion, identical candidate budget, scene-level GPU performance.

## 7. Проверка гипотезы «100× легче без потери разрешения»

Для одного 1024×1024 BC7 mip payload = `16×(1024/4)² = 1 048 576` байт. При `100×` уменьшении это `10 485,76` байт, около **0,08 bpp** вместо 8 bpp. В обычном BC7 этого быть не может. Даже при сохранении пиксельных размеров `W,H` на высокодетализированной произвольной текстуре такой битрейт не обеспечивает универсальное сохранение содержания и качества.

Если sidecar, словарь по нескольким текстурам или lossless entropy coder всё-таки даёт 100× на **специальном высокоизбыточном** наборе, нужно указать: этот набор, размер словаря, его амортизацию, lossless/lossy режим, PSNR/SSIM, скорость загрузки и **конечные BC7 VRAM bytes**. Сравнение только с несжатым RGBA или PNG — не равно «100× лучше BC7».

## 8. Репликационный протокол

Таблица каждого теста: `dataset_id, source_family, image_sha256, split, codec_sha, encoder_preset, CPU, GPU, threads, trial, mode, params_hash, MSE, PSNR, SSIM, LPIPS, input_bytes, disk_bytes, dds_bytes, gpu_bytes, total_encode_ms, transcode_ms, sample_fps`. Сохранять raw CSV, SHA256, environment, профили сборки и исходные изображения с законной лицензией. Обеспечить `make benchmark` / GitHub Actions smoke + standalone PC harness, блокирующий перезапись исходных данных.

## 9. Условия успешного вывода

- H2 доказано лучше B0 по additive MSE **при указанной длительности работы и конкретных входных изображениях** (только если данные подтверждают).
- H3 faster than H2 at bounded loss (если измерено).
- Внешний контейнер реально уменьшает disk bytes, не давая неправильной картины GPU RAM (если измерено).
- Любая гипотеза может быть отвергнута; это содержательный результат.

## Источники

[Microsoft BC7](https://learn.microsoft.com/en-us/windows/win32/direct3d11/bc7-format) · [Khronos KTX2/UASTC](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXDeveloperGuide.md) · [QuickBC7 2026](https://doi.org/10.1016/j.cag.2026.104631) · [NVIDIA SIGGRAPH 2023](https://doi.org/10.1145/3592407) · [Cawley–Talbot 2010](https://www.jmlr.org/papers/v11/cawley10a.html).
