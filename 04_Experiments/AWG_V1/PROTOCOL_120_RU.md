# AWG-BC7 v1 — полноразмерный протокол эксперимента на 120 текстурах

**Дата:** 05.12.2026. **Зарегистрированная тема диссертации не изменяется.**

> **Статус:** реализованная программная схема и запущенный benchmark; окончательные результаты заносятся сюда только после успешного аудита исходных CSV. Измерения на GitHub-hosted Ubuntu CPU **не заменяют** повторяемый эксперимент на фиксированном пользовательском ПК и GPU.

## 1. Источник данных

[`resources/textures/train/albedo`](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/resources/textures/train/albedo) содержит 120 исходных PNG-изображений размером 1024×1024, по 20 изображений для шести групп Brick/Fabric/Metal/Organic/Stone/Wood. Исходные PNG не изменяются. В RGBA PNG alpha отбрасывается без композитинга; расчёты проводятся в целочисленном пространстве RGB code values, **не** в линейном свете.

Сохраняется V3 детерминированное разбиение 12 train, 4 validation и 4 test на группу (72/24/24) по SHA256 от `seed:image_id`, с seed `wavelet-bc7-v3-independent-2026-11-18`. Это разделение файлов **не доказывает независимость происхождения или семейств текстур**. Тестовые изображения уже фигурировали в прежних исследованиях V3, поэтому для внешней generalization нужны другие коллекции.

## 2. Реализация энкодера

Блоковая реализация расположена в [`native/awg_v1/awg_block.cpp`](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/native/awg_v1/awg_block.cpp). Применяется библиотека bc7enc с фиксированным commit [b9438627](https://github.com/richgel999/bc7enc_rdo/commit/b9438627eef73a1157e84201b6fa6eb2ffd6d9f0), автор Richard Geldreich, лицензия MIT. Этот кодек умеет для opaque RGB режимы BC7 1 и 6, **но не решает задачу оптимального выбора всех восьми BC7 modes**.

Для каждого независимого блока 4×4 вычисляются две шкалы ортонормального Haar:
```text
F_b = sum squared LH/HL/HH first-level coefficients
G_b = sum squared LH/HL/HH second-level coefficients of LL
A_b = sum squared LL second-level coefficients
r_b = (F_b+G_b)/(F_b+G_b+A_b+10^(-12))
```
`r_b` — безразмерный proxy высокочастотной доли энергии, **не** доказанный показатель визуальной важности.

Пороговые изменения первого уровня:
```text
S_t(w) = sign(w) max(|w| - t, 0)
t_fixed2 = 2, t_fixed8 = 8, t_adaptive = 8(1 - 0.85 r_b)
```
Сохраняется 1024×1024 и стандартный 128-bit/4×4 BC7 payload.

## 3. Сравниваемые режимы

| Режим | Политика | BC7-вызовов/блок | Гарантия SSE не хуже baseline |
|---|---|---:|---|
| `baseline` | неизменённый RGB, bc7enc mode 1/6, partitions 64 | 1 | эталон |
| `fast_plain` | неизменённый RGB, bc7enc mode 6, reduced search | 1 | нет |
| `wavelet_fast` | по `r_b`: soft8+fast mode6, soft2+fast mode6 или без фильтра/full BC7 | 1 | нет |
| `routed_exact` | baseline + один Wavelet-кандидат; точная проверка decode RGB SSE | 2 | да, если корректен decoder |

**Критический confounding:** `fast_plain` и `wavelet_fast` отличаются **не только** Wavelet-фильтрацией, но и выбором параметров codec на высокодетальных блоках. Поэтому их разница характеризует эффект **совместной политики обработки и выбора профиля**, но пока **не изолирует** чистый эффект Wavelet. Для чистой абляции необходимо добавить режим `wavelet_routing_without_preprocess` с той же policy выбора mode6/full, но всегда с оригинальными пикселями.

`routed_exact` по построению вызывает кодировщик в два раза чаще на блок и не считается ускоренной версией. Небольшие улучшения SSE — ожидаемое следствие baseline fallback и выбора лучшего кодирования.

## 4. Показатели

`MSE = SSE/(3WH)`; `PSNR = 10log10(255²/MSE)`; MAE, SSIM через scikit-image, `data_range=255`, `channel_axis=2`. Все метрики относятся к **исходной RGB-текстуре**, а не к предобработанному входу.

`encode_ms_median` измеряется C++ `steady_clock` для полного native block encoder прохода; включает wavelet-анализ, выбор и необходимые decode при exact selection, исключает PNG read, запись DDS и вычисление итоговых quality metrics. Основной workflow запускает **один прогрев и два измерения**, по которым записывает медиану, минимум/максимум и число candidate calls. Это не статистика устойчивой производительности процессора при многократном независимом запуске приложения.

BC7 payload для каждого 1024×1024 mip равен 1 048 576 байт; DDS-контейнер равен 1 048 724 байта. Снижение VRAM при том же формате не является целью данного эксперимента.

## 5. Автоматический контроль

[Workflow на 120 изображениях](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/workflows/awg-v1-120.yml) работает в шести параллельных заданиях. Каждый обрабатывает 20 изображений × 4 режима; общий план: **480 строк**. Проверяются SHA256 120 PNG, V3 split, 8bpp payload, SSE↔MSE↔PSNR и baseline safeguard exact selector. Класс исходника фиксируется в CSV.

[Дополнительный Windows Decoder Crosscheck](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/workflows/awg-v1-texconv-crosscheck.yml) сравнивает независимое декодирование BC7 через Microsoft DirectXTex `texconv` с bc7decomp; это необходимая проверка стандартизованного BC7 bitstream.

## 6. Ограничения научного вывода

- Одна исходная коллекция, возможно зависимые условия генерации материалов, ранее использовавшаяся в V3.
- GitHub Actions-hosted виртуальные CPU не равны аппаратуре пользовательского ПК; неизвестно постоянство нагрузки и фоновых задач.
- Сравнение с несколькими качественно-сопоставимыми конкурентами (DirectXTex, QuickBC7, ispc_texcomp и пр.) **не выполнено**.
- Не проверены GPU decoding/sampling, FPS, sRGB linearization и perceptual критерии на рендеренных сценах.
- Одного PSNR/SSE недостаточно для утверждений о визуальном превосходстве.
- До изучения полных текстов patent claims нельзя утверждать алгоритмическую патентную новизну.
- Для дальнейшей настройки после оценки всех 120 понадобится новый, независимый внешний тестовый набор.
