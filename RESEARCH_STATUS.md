# Research evidence status (2026-12-03)

## Confirmed in code / workflow protocol
- Registered Russian title: **ИССЛЕДОВАНИЕ ВЛИЯНИЯ АДАПТИВНОЙ ВЕЙВЛЕТ-ПРЕДОБРАБОТКИ НА КАЧЕСТВО БЛОЧНОГО СЖАТИЯ ТЕКСТУР BC7**.
- Source code frozen point: `WaveletBC7-Texture-Compression@565ec67ec80e1a34c68f65a6deb48647ca1d1365`, branch `experiment/v3-independent-split-validation`; this is **not** the source repo default main branch.
- Source: `src/wavelet.py`: single-level 2D DWT, default Haar, soft-threshold detail bands; adaptive threshold `strength * (1 - 0.85 * local_edge)` where `local_edge` derives from smoothed Sobel gradient.
- Encodes with DirectXTex texconv, pairs original RGB with decoded BC7 image.
- RGB-only albedo; original image alpha is ignored, without blending or altering source files.
- 120 images, six material groups x20, 72 reserved train /24 validation /24 held-out test.
- Validation: 24 images x 9 arms = 216 planned rows; test: 24 x3 =72 planned rows. V3 train 72 are not used in parameter fitting.
- Validation selection based on mean paired PSNR against baseline, no held-out test used for selection.

## Confirmed workflow runs (previously observed as success; recheck when preparing final report)
- [Validation 44264613921](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/44264613921)
- [Test 44277231913](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/44277231913)

## Not yet independently audited in this thesis workspace
- Actual numerical V3 CSV values and confidence intervals.
- Full per-material pooled summary and independent re-aggregation.
- Verifiable origin/license/provenance of each of the 120 textures.
- Whether repeated timing runs support stable performance statements.
- Comparison with Daubechies wavelets and decomposition levels.
- Full peer-reviewed literature coverage and library-verified GOST bibliography.

**Never represent proposed analyses as completed experiments, nor assume a positive BC7 quality gain.**