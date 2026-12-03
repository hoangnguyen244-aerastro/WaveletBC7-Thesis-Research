# EXP-004 — Error decomposition (proposed)

Hypothesis: Wavelet and BC7 errors interact in the final RGB reconstruction. Store or recompute matched original I, preprocessed I', and decoded I_hat. Test `MSE_total = MSE_wavelet + MSE_codec + 2 * mean(e_wavelet * e_codec)` per image. Keep the same color channel, dynamic range, pixel and rounding conventions. **Not run**.