# V3 frozen evidence index

Source: [WaveletBC7-Texture-Compression](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression)
Branch: `experiment/v3-independent-split-validation`
Commit: `565ec67ec80e1a34c68f65a6deb48647ca1d1365`

| Evidence | Link / run |
| --- | --- |
| Validation workflow | [Run 44264613921](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/44264613921) |
| Held-out test workflow | [Run 44277231913](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/44277231913) |
| Validation split code | [prepare_v3_validation.py](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/565ec67ec80e1a34c68f65a6deb48647ca1d1365/scripts/prepare_v3_validation.py) |
| Parameter selection code | [select_v3_parameters.py](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/565ec67ec80e1a34c68f65a6deb48647ca1d1365/scripts/select_v3_parameters.py) |
| Test configuration code | [prepare_v3_test.py](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/565ec67ec80e1a34c68f65a6deb48647ca1d1365/scripts/prepare_v3_test.py) |

Per-category validation artifacts: `v3-validation-brick`, `-fabric`, `-metal`, `-organic`, `-stone`, `-wood`.
Held-out: `v3-heldout-test-brick`, `-fabric`, `-metal`, `-organic`, `-stone`, `-wood`; plus `v3-locked-selection`.

Expected observations: 24 validation images × 9 configurations =216 rows; 24 held-out ×3=72 rows. These are **expected counts** from the script; actual CSV row counts must be checked before using numerical results.

Source GitHub Actions artifacts had 60-day retention configured and may eventually expire: preserve lawful research data/evidence with checksums.

**Audit gate:** verify exact original raw CSV rows, locked selection JSON, manifests, codec config and SHA256; then aggregate by matched image and material before citing PSNR, SSIM or CI values.

No validated numeric tables have been committed here yet.