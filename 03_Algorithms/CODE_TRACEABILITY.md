# Algorithm ↔ source mapping

All paths below refer to [code commit 565ec67](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/commit/565ec67ec80e1a34c68f65a6deb48647ca1d1365).

| Concept | Actual file | Notes |
| --- | --- | --- |
| Haar / fixed / adaptive threshold | `src/wavelet.py` | single-level `dwt2`, edge-adaptive soft threshold |
| RGB extraction, alpha ignore policy | `src/wavelet_bc7/rgb_policy.py` | no alpha compositing |
| BC7 encode/decode wrapper | `src/wavelet_bc7/codec.py` | texconv executable |
| Metric computation | `src/metrics.py`, `src/wavelet_bc7/research.py` | PSNR, SSIM, MAE, Sobel-based edge MAE |
| Experiment runner / source hashes | `src/wavelet_bc7/research.py` | outputs raw CSV and environment |
| Paired statistics | `src/wavelet_bc7/analysis.py` | bootstrap percentile CI |
| Frozen material split | `scripts/prepare_v3_validation.py` | 12 / 4 / 4 per category |
| Validation-only parameter selection | `scripts/select_v3_parameters.py` | select highest mean paired ΔPSNR |
| Held-out test config | `scripts/prepare_v3_test.py` | selected arms locked |
| Workflow execution | `.github/workflows/v3-validation.yml`, `.github/workflows/v3-heldout-test.yml` | GitHub Actions |
| Research GUI (pilot scope) | `desktop/main.py`, `docs/research_studio.md` | does exist; do not claim production-ready |

**A formal software module audit** and code-linked line references should be performed before writing the thesis algorithm chapter.