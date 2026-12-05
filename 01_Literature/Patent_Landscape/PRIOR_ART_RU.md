# Патентный и научный поиск предшествующего уровня техники — 05.12.2026

**Статус:** предварительный открытый поиск. **НЕ** юридическая экспертиза патентоспособности или свободы использования (Freedom to Operate). Отсутствие найденного документа не доказывает отсутствия заявки: некоторые заявки не опубликованы на дату проверки, существуют другие юрисдикции и языки. Не выдавать этот список за полный патентный поиск.

## Известные близкие патентные документы

| Документ | Приоритет / событие | Краткое содержание, относящееся к идее | Последствие для дизайна |
|---|---|---|---|
| [US8452111B2](https://patents.google.com/patent/US8452111B2/en), *Real-time compression and decompression of wavelet-compressed images* | заявка 2008, патент опубликован 2013 | тайловые wavelet trees, переменная степень сжатия, декодирование средствами GPU/shader | комбинация Wavelet+GPU-texture и адаптивное сохранение деталей давно известна |
| [US12711665B2](https://patents.google.com/patent/US12711665B2/en), *Optimized partition selection for BC7 texture encoding* | выдан 18.08.2026 (проверено по официальному USPTO Gazette) | предвыбор BC7 partition по направленным градиентам и оценкам блоков | избегать заявлений о новизне простого gradient-to-partition mapping |
| [US12718419B2](https://patents.google.com/patent/US12718419B2/en), *Optimized compression mode selection for BC7 texture encoding* | опубликован как grant в 2026 | механизмы предварительного выбора BC7 mode и оценки ошибок | mode selection и упрощённые прокси-оценки ранее разработаны |
| [US20260030798A1](https://patents.google.com/patent/US20260030798A1/en), *Efficient compression mode selection for BC7 texture encoding* | опубликован 29.01.2026; Google Patents: pending по дате просмотра | оценка projection / endpoint-quantization / interpolation-index errors для BC7 modes | approximation-driven fast search и mode error predictors могут перекрывать планируемые claims |
| [US20250014226A1](https://patents.google.com/patent/US20250014226A1/en), *Optimized partition selection for BC7 texture encoding* | опубликован 09.01.2025 | анализ градиентов, shortlist partition кандидатов | учитывать patent family и claims, не только названия |

**Проверка стадий нужна отдельно:** некоторые документы — разные члены одной семьи или related continuation, а заявки — не автоматически действующие патенты. Юрисдикция, срок, действующие claims, лицензионные исключения и ограничения использования могут различаться.

## Критическая научная литература (не только патенты)

1. Mavridis, Papaioannou (2012), [DOI 10.1111/j.1467-8659.2012.03203.x](https://doi.org/10.1111/j.1467-8659.2012.03203.x): Wavelet decomposition + DXTC/BC7.
2. Andries, Lemeire, Munteanu (2016 online), [DOI 10.1007/s00371-016-1269-1](https://doi.org/10.1007/s00371-016-1269-1): scalable wavelet texture codec.
3. Lee, Nah (2026), [DOI 10.1016/j.cag.2026.104631](https://doi.org/10.1016/j.cag.2026.104631): QuickBC7; ускорение выбора mode/partition при benchmark.
4. Vaidyanathan et al. (2023), [DOI 10.1145/3592407](https://doi.org/10.1145/3592407): random-access neural compression с иным декодером и моделью хранения.
5. Khronos, [KTX Developer Guide](https://github.com/KhronosGroup/3D-Formats-Guidelines/blob/main/KTXDeveloperGuide.md): UASTC/RDO/supercompression и последующее BC7 transcoding.

**Опасный общий вывод:** «на основе Wavelet и BC7» уже нельзя считать непрерывным пространством изобретательского первенства. Нужна точная claim chart: отдельно существующие признаки, способ совместного расчёта, проверяемый технический эффект и отличие от опубликованных claim sets.

## Следующие этапы настоящей патентной экспертизы

- искать на Google Patents, Espacenet/EPO, WIPO PATENTSCOPE, USPTO и национальных реестрах с ключевыми терминами на английском и русском, а также по CPC/IPC классификациям G06T9/00, G06T11/10 и связанным кодам;
- раскрывать families/citations/continuations, проверять priority date vs filing, независимые claims и legal status в исходном реестре каждой страны;
- фиксировать даты и exact URLs, анализировать патенты не только по названиям/abstract, но по **независимым пунктам формулы**;
- сопоставлять будущую конкретную математическую реализацию с каждой найденной формулой требований; документировать отличительные признаки и корректную метрику эффекта;
- прежде чем утверждать «unpatented» или подавать заявку, получить заключение профильного патентного поверенного; избегать публичного раскрытия потенциально охраноспособной конкретной реализации до консультации о стратегии подачи и условиях публикации.

**Научная новизна диссертации и патентная новизна/изобретательский уровень — разные юридические и академические вопросы.** Успешная магистерская работа не обязана содержать новый патент, а наличие патента на родственные методы не исключает всех возможных усовершенствований.
