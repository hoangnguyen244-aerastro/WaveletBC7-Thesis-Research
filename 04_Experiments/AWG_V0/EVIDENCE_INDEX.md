# AWG-BC7 v0 — Evidence index

**Experimental status:** code and unit tests implemented 2026-12-05; workflow created. A successful CI outcome, if present, only verifies a small synthetic BC7 proof-of-feasibility.

- [AWG v0 source module](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/src/awg_bc7/core.py)
- [Synthetic runner](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/scripts/run_awg_pilot.py)
- [Pure Python unit tests](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/main/tests/test_awg_v0.py)
- [Windows and Linux Actions runs (check current status)](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/actions/workflows/awg-v0-pilot.yml)
- [Documentation: exact interpretation and reproducibility](PROTOCOL_RU.md)

## Raw evidence checklist

- [ ] Successful end-to-end Windows BC7 encoding + independent decoding run verified.
- [ ] Correct `raw_results.csv` (four synthetic patterns × six methods = 24 rows).
- [ ] Independent merged DDS pixel-equivalence checks confirmed for both selectors.
- [ ] Original filenames, version hashes and `environment.json` attached to run.
- [ ] Numeric CSV archived **durably**, not only in a time-expiring Actions artifact.
- [ ] Verified real-world texture benchmark, not only synthetic smoke.
- [ ] Independent validation/test without source-family leakage.
- [ ] Quality-time baseline and block-wise speed-optimization compared to current encoders.

**Never cite unchecked or incomplete runs as successful.** The previous V3 held-out results are not validation evidence for the new AWG code.
