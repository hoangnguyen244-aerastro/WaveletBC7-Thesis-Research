# AWG-BC7 v2 — научный отчёт по 936 измерениям на 72 обучающих текстурах

**Статус:** завершённые и проверенные CPU-эксперименты, не независимый внешний тест. В работе используются только 72 TRAIN изображения размером 1024×1024 (12 на каждый материал Brick/Fabric/Metal/Organic/Stone/Wood) из прежней, уже изученной в v1 коллекции 120 изображений.

## Как воспроизвести и проверить

- [Полный отчёт, 13 вариантов и обучение Pareto](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/REPORT.md)
- [Все 936 исходных измерений](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/raw_72x13.csv)
- [792 пары различий относительно baseline](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/paired_72x11.csv)
- [Проверка SHA256 всех 72 PNG, математических формул, бюджетов 10/25/50 и исходной версии](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/VALIDATION.json)
- [Сохранённые конфигурации и версии по каждому материалу](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v2_train72/per_material)
- [Исполняемый git commit v2](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/commit/90542abcf061bf8643c8f51f4ef1c3bb33a629bd) (upstream bc7enc MIT commit b9438627eef73a1157e84201b6fa6eb2ffd6d9f0).
- [Windows/MSVC совместимость + Microsoft DirectXTex независимый decode](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/47484784733) — успешно, шесть полных 1024×1024 DDS и нулевое расхождение RGB.

## Что изменилось по сравнению с v1

AWG v1b показал ухудшение PSNR из-за непосредственной Wavelet-soft-threshold предобработки. В v2 исходный RGB **вовсе не фильтруется**. Два независимых способа кодирования одного исходного блока (fast mode 6 и более полный режим bc7enc 1/6) сравниваются по точной SSE. Дополнительному кодированию подвергаются только K выбранных блоков. Такой выбор гарантирует SSE_v2 ≤ SSE_fast, но не гарантирует SSE_v2 ≤ SSE_full.

Методы ранжирования при равном K: deterministic random, RGB variance, Haar detail energy, fast BC7 decoded SSE, combined Haar×error score. Измерены K=10%,25%,50% от 65536 блоков.

## Основная таблица

| Метод | Средний PSNR, dB | Mean native encode, ms | ΔPSNR vs full, dB |
|---|---:|---:|---:|
| BC7 baseline | 45,1645 | 510,91 | 0 |
| BC7 fast | 43,4956 | 35,34 | −1,6688 |
| Random 25% | 43,8409 | 170,19 | −1,3235 |
| Variance 25% | 44,2428 | 176,21 | −0,9217 |
| Haar 10% | 43,9062 | 98,95 | −1,2583 |
| Haar 25% | 44,2366 | 176,92 | −0,9279 |
| Haar 50% | 44,6555 | 307,50 | −0,5090 |
| Error 10% | 44,3514 | 90,75 | −0,8131 |
| **Error 25%** | **44,7470** | **168,08** | **−0,4174** |
| Error 50% | 45,0225 | 297,54 | −0,1420 |
| Haar×error 10% | 44,3157 | 98,71 | −0,8487 |
| Haar×error 25% | 44,6994 | 176,59 | −0,4651 |
| Haar×error 50% | 44,9937 | 306,85 | −0,1708 |

Все результаты — усреднённые по исходным 72 изображениям, с одним прогревом и двумя измеренными native encode проходами на изображение/метод. Разные группы материалов выполнялись на отдельных GitHub-hosted CPU, что ограничивает перенос выводов о времени на другую машину.

## Парето-эффективные методы

Для двух целей — максимизации среднего PSNR и минимизации среднего native CPU encode time — фронт Парето на TRAIN содержит: **fast BC7, error10, error25, error50, full BC7 baseline**.

**Ни один Wavelet-вариант не улучшил эту границу.** Это важный отрицательный результат для исследуемых Haar-эвристик. При K=25% error-only точнее, чем Haar×error (+0,0477 dB PSNR), и быстрее (168,08 против 176,59 ms).

Если исследователь согласен на потерю не более **0,5 dB среднего PSNR** относительно полного BC7, выбранный на TRAIN оптимальный бюджет — **error25**, ускорение примерно 3,04× относительно среднего времени полного BC7, но нет выигрыша в самом PSNR. Для потери не более 0,1 dB подходит только полный baseline. При 1,0 dB допуска — error10, с приблизительным ускорением 5,63× относительно отношения средних времен.

Эти критерии выбраны **по результатам TRAIN**; они НЕ подтверждены независимым test. Следовательно, нельзя утверждать глобально оптимальный «новый кодек, превосходящий все BC7 энкодеры».

## Проверка сохранения данных и совместимости

На всех выходах полезный BC7 размером 1048576 байт на изображение 1024×1024 без mip. Одинаковое изображение, одинаковый формат: **снижение GPU VRAM и объёма BC7 payload отсутствует по конструкции**.

Точная RGB-SSE на каждом сравниваемом кандидате и добавление не более одного full encode в выбранных K блоках обеспечивают гарантированное неувеличение SSE относительно fast BC7; данное неравенство и монотонность 10/25/50 бюджетов проверены автоматически.

Патентная новизна, выигрыш FPS/GPU, независимость происхождения исходных текстур и качественно-сопоставимый benchmark против QuickBC7, bc7e/ispc_texcomp и других кодеров ещё не установлены.

## Научное продолжение

Для восстановления существенного компонента **адаптивной Wavelet-предобработки** в диссертации можно исследовать не изменение RGB-сигнала, а прогнозирование *дополнительного выигрыша в SSE* от кодирования второго кандидата через Haar-ориентации, распределение частотных полос и качество предварительного блока. Необходимо сравнивать такой предиктор с error-only контролем при одинаковых K и не подгонять гиперпараметры на ранее открытом test. Потребуется новый, ранее не использовавшийся независимый набор texture assets.


## Наглядные графики для читателя

- [Диаграмма Парето: средняя PSNR vs native CPU encode time](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/pareto_quality_time.png)
- [Чувствительность к бюджету 10/25/50%: ΔPSNR относительно fast BC7](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/evidence/awg_v2_train72/gain_vs_upgrade_budget.png)
- [Зафиксированные три профиля speed/balanced/quality (TRAIN selection only)](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/configs/awg_v2_pareto_profiles.json)

Графики являются **описательными графиками 72 TRAIN**. Они не показывают статистические доверительные интервалы от независимых источников и не заменяют внешнюю проверку.
