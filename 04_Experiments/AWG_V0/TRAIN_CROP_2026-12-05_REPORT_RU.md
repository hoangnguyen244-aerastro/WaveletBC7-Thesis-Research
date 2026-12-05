# AWG-BC7 v0 — результат проверки на шести реальных texture crops из TRAIN

**Дата:** 05.12.2026. **Статус:** успешный, независимо проаудированный *software smoke test*, не защищённый test set и не экспериментальная оценка качества на репрезентативной выборке. Исходный набор из шести категорий имеет только по одной **64×64 центральной области** от одного изображения каждой категории, выбранного из зарезервированной `train`-части V3.

## Первичные файлы и подтверждение происхождения

- [GitHub Actions run 47477057697](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/47477057697) — Windows runner, реальный BC7 `texconv`, проверки выбраных DDS-пикселей.
- [Сохранённые 121 файлы, включая CSV и DDS](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v0/train_crop_ci_47477057697).
- [Аудит SHA256, исходных PNG, строки CSV, BC7-геометрия](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v0/train_crop_ci_47477057697/EVIDENCE_AUDIT.json).
- [Исходные 36 строк CSV](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v0/train_crop_ci_47477057697/raw_results.csv).
- [Provenance: названия файлов, исходные SHA256, train split и координаты crop](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v0/train_crop_ci_47477057697/input_provenance.json).

## Подтверждённая таблица SSE

| Материал, 1 TRAIN crop 64×64 | BC7 baseline SSE | AWG routed SSE | AWG exhaustive SSE |
|---|---:|---:|---:|
| Brick | 63 073 | 62 925 | 62 920 |
| Fabric | 2 407 | 2 407 | 2 407 |
| Metal | 24 604 | 24 564 | 24 564 |
| Organic | 14 249 | 14 249 | 14 242 |
| Stone | 203 005 | 202 425 | 202 425 |
| Wood | 94 287 | 94 204 | 94 047 |

`SSE=Σ_{x,y,c}(I_{xyc}-J_{xyc})²` по RGB-каналам. Значения **не** являются MSE; `MSE=SSE/(64·64·3)`. Каждый выходной DDS имеет 4244 байта (из них полезный BC7 payload = 4096), одинаковый размер для всех методов.

В каждом из шести приведённых технических тестов exhaustive SSE не превосходит routed и baseline. Это ожидаемая **логика минимизации и baseline fallback**, а не подтверждение статистической эффективности Wavelet. Для Fabric получено равенство всех трёх схем. Корректная научная интерпретация: один технический тест каждого материала не подтверждает обобщаемость на произвольные texture того же типа.

## Контроль отсутствия утечки данных

Исходный manifest содержит детерминированное V3-разбиение по категориям. Для каждой категории выбрана одна исходная PNG с `split=train`; список и хеши исходников проверены в отдельной Ubuntu GitHub Actions проверке (workflow [47477307683](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/47477307683)). В этой работе **не использовались** изображения из validation или held-out test. Протокол с crop не является новым независимым test и не должен применяться для итогового вывода об эффективности.

## Что по-прежнему НЕ подтверждено

- улучшение encoder speed: AWG v0 формирует четыре полноразмерных варианта до выбора, что требует **большего** числа дорогостоящих BC7 encode;
- возможность улучшения вместо сильных режимов BC7-кодеров;
- выигрыш в VRAM, при стандартном BC7 фиксированном 8 bpp;
- патентная новизна или отсутствие ранее зарегистрированных похожих алгоритмов;
- значимость изменения SSIM/PSNR на полном размере 1024×1024, независимом датасете или других видеокартах;
- работоспособность ускоренного блокового BC7-encoder: он пока не реализован.

## Следующий научный шаг

Создать BC7 block encoder API, где wavelet-guided routing **реально исключает** дорогую работу с кандидатами, а не только последующее сравнение; спланировать family-disjoint независимую выборку, quality-matched энкодеры и PC benchmark с повторными временами. Новые результаты должны оформляться отдельно от V3 и данного debug-протокола.
