# AWG-BC7 v0 — Evidence index

**Experimental status:** code and unit tests implemented 2026-12-05; workflow created. A successful CI outcome, if present, only verifies a small synthetic BC7 proof-of-feasibility.

- [AWG v0 source module](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/src/awg_bc7/core.py)
- [Synthetic runner](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/scripts/run_awg_pilot.py)
- [Pure Python unit tests](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/tests/test_awg_v0.py)
- [Windows and Linux Actions runs (check current status)](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/workflows/awg-v0-pilot.yml)
- [Documentation: exact interpretation and reproducibility](PROTOCOL_RU.md)

## Raw evidence checklist

- [x] Successful end-to-end Windows BC7 encoding + independent decoding run verified ([CI 47476831589](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/runs/47476831589)).
- [x] Correct `raw_results.csv` (four synthetic patterns × six methods = 24 rows).
- [x] Independent merged DDS pixel-equivalence checks confirmed for both selectors.
- [x] Original filenames, version hashes and `environment.json` attached to run.
- [x] Numeric CSV, DDS and source PNGs [archived durably in GitHub](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/tree/main/evidence/awg_v0/ci_run_47476831589) after hash/format/SSE audit.
- [ ] Verified real-world texture benchmark, not only synthetic smoke.
- [ ] Independent validation/test without source-family leakage.
- [ ] Quality-time baseline and block-wise speed-optimization compared to current encoders.

**Never cite unchecked or incomplete runs as successful.** The previous V3 held-out results are not validation evidence for the new AWG code.

- [📊 Scientific reading of this synthetic-only result](SYNTHETIC_2026-12-05_REPORT_RU.md)
