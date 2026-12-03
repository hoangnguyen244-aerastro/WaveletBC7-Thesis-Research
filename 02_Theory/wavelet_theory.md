# Wavelet theory notes — draft

V3 applies `pywt.dwt2(plane, "haar", mode="symmetric")` per R/G/B channel, one level. The low-frequency LL coefficients are retained; detail bands LH/HL/HH undergo soft thresholding.

Soft threshold: `S(c,t) = sign(c) * max(abs(c)-t, 0)`.

Fixed variant: `t = strength`.

Adaptive variant from actual code: calculate a normalized Sobel edge map (with Gaussian smoothing `sigma=2`, normalize by 95th percentile), resize to DWT-cell grid, and set `t(x,y)=strength*(1-0.85*edge(x,y))`.

Reconstruct with `pywt.idwt2`; round, clip to [0,255], cast uint8.

**Do not claim BayesShrink, multi-level DWT, db2/db4 experiments, or energy-optimized threshold selection** unless actually implemented and separately validated.

Theoretical references for later verification: Mallat 1989; Donoho 1995; Chang et al. 2000.