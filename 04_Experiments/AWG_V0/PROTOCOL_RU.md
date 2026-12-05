# AWG-BC7 v0 — методика первого тестового запуска

**Дата:** 05.12.2026. **Объект:** предварительная инженерная проверка новой, ещё не подтверждённой научно схемы. **Не** окончательный эксперимент диссертации.

## Гипотеза и схема

Один и тот же оригинальный RGB 64×64 проходит четыре пути: `baseline`, `soft_2`, `soft_8`, `adaptive_8`. Двухуровневое Haar-разложение используется **для признаков** внутри блоков 4×4; soft-threshold применяется к коэффициентам первого уровня. Все кандидаты кодируются одинаковым Microsoft BC7/DirectXTex, декодируются и сравниваются с исходным RGB.

Результат строится посредством копирования 16 байт выбранного BC7-кандидата для каждого блока. Два режима выбора — `exhaustive` и `routed` — оставляют оригинальный BC7 среди допустимых кандидатов. Для `routed` используются два фиксированных порога отношения энергий `0,02` и `0,15`.

Из-за полного кодирования **всех** изображений до выбора нельзя сообщать об ускорении encoder. Общая стоимость AWG v0 скорее выше baseline; полностью корректное benchmark сравнение будет возможно после реализации block-wise encoder.

## Файлы и команды

[Код](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/src/awg_bc7/core.py) · [Runner](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/scripts/run_awg_pilot.py) · [Unit tests](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/tests/test_awg_v0.py) · [Workflow](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/workflows/awg-v0-pilot.yml)

На Windows, в корне repository исходного кода:

```powershell
python -m pip install -r requirements.txt pytest
python -m pytest tests/test_awg_v0.py tests/test_dds.py -q
python -m scripts.run_awg_pilot --output-dir results/experiments/awg_v0/replicate_01 --size 64 --seed 20261205
```

Runner откажется перезаписывать непустую папку. GitHub Actions сохраняет `raw_results.csv`, PNG/DDS, `environment.json`, `protocol.json`, `sha256_manifest.json`, `REPORT.md` как artifact с ограниченным сроком хранения.

## Контроль качества

- **QC-1:** входы `HxWx3 uint8`, H/W кратны 4, один mip, BC7 DX10 DDS.
- **QC-2:** все кандидаты имеют идентичную геометрию, формат и заголовки.
- **QC-3:** декодированная итоговая мозаика попиксельно равна выбранным блокам исходных candidate decoder outputs.
- **QC-4:** строгое `SSE_{chosen}≤SSE_{baseline}` при одинаковом оригинальном RGB.
- **QC-5:** файл BC7 output имеет равный baseline payload, без claims 100× экономии.
- **QC-6:** время полного кодирования каждого кандидата учтено, а не скрыто за временем selector.

## Границы интерпретации

Четыре искусственных паттерна — это unit/smoke tests. Они не представляют независимый природный texture dataset и не позволяют сделать вывод о статистической значимости, превосходстве QuickBC7/DirectXTex, скорости GPU sampling либо новизне по патентам.

Следующий этап после успешного smoke: блоковый интерфейс encoder, подготовка независимого лицензированного набора, заранее объявленные метрики, family-level split, сравнение с несколькими качественно-сопоставимыми BC7-пресетами. Эти работы **не маркируются как выполненные**.
