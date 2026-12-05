# EN-003 — Chang, Yu & Vetterli (2000): BayesShrink как контекст

**Статья:** S. Grace Chang, Bin Yu, Martin Vetterli. *Adaptive Wavelet Thresholding for Image Denoising and Compression*. IEEE Transactions on Image Processing 9(9), 1532–1546, 2000. [DOI](https://doi.org/10.1109/83.862633) · [PDF](https://www.math.ucdavis.edu/~saito/data/quantization/chang-yu-vetterli.pdf).

**Прочитаны:** аннотация и постановка задачи: авторы разрабатывают порог из байесовской модели с generalized Gaussian prior; порог адаптируется к полосам wavelet по оценкам параметров. Вторая часть работы касается связи пороговой обработки с квантованием и сжатием изображений.

## Формула и ограничения

Известная форма порога BayesShrink: `T_B = sigma_noise² / sigma_signal` (при положительной оценке signal spread; в разных реализациях предусматривается особый случай нулевой дисперсии). Требуются оценки шума и коэффициентов; единицы измерения — величины wavelet coefficients.

**Наш код `src/wavelet.py` не реализует эту модель.** Там `t(x,y)=strength*(1-0.85*E(x,y))` зависит от нормированной карты границ; `strength` выбирается по PSNR на validation. Нельзя называть реализованный алгоритм BayesShrink, а число `0.85` — байесовской константой.

## Для диссертации

- §2.5: пример основанной на статистике адаптации порога.
- §3.5: противопоставление адаптации *по subband/noise statistics* и нашей адаптации *по spatial edge map*.
- §3.7: критерий выбора `strength` — внешний BC7-quality metric, а не минимизация шума.
- Обоснование «лучше на границах» остаётся проверяемой гипотезой, не универсальным результатом статьи.
