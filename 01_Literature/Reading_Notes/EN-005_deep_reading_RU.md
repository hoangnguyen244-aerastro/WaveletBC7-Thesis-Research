# EN-005 — Wang et al. (2004): SSIM

**Статья:** Zhou Wang, Alan C. Bovik, Hamid R. Sheikh, Eero P. Simoncelli. *Image Quality Assessment: From Error Visibility to Structural Similarity*. IEEE Transactions on Image Processing 13(4), 600–612, 2004. [DOI](https://doi.org/10.1109/TIP.2003.819861) · [авторская страница](https://eceweb.uwaterloo.ca/~z70wang/publications/ssim.html).

**Изучены:** сравнение яркости `l`, контрастности `c` и структуры `s`; локальное вычисление и объединение в структурную меру.

При стандартных параметрах можно записать:

```text
SSIM(x,y) =
 ((2 mu_x mu_y + C1)(2 sigma_xy + C2)) /
 ((mu_x² + mu_y² + C1)(sigma_x² + sigma_y² + C2))
```

Тут `mu` — локальное среднее, `sigma²` — локальная дисперсия, `sigma_xy` — локальная ковариация, `C1,C2` — стабилизаторы.

**В V3:** `structural_similarity(a,b, channel_axis=2, data_range=255)` из scikit-image с настройками по умолчанию библиотеки. Это не автоматически идентично исходному MATLAB-процессу автора или рекомендуемому downsample for viewing. Нужно указывать версию scikit-image из `environment.json`.

Другие показатели: `PSNR=10 log10(255²/MSE)` и `MAE=mean(|I-I_hat|)`. Ни один индекс сам по себе не исчерпывает воспринимаемое визуальное качество.
