# Theory and mathematical integrity

Core topics: DWT (single level, Haar in the V3 implementation); thresholding; edge maps; fixed-rate BC7; RGB-only PSNR, SSIM, MAE, Edge MAE. Clearly distinguish definitions, mathematical identities, assumptions and experimentally validated statements.

### Error identity
Let `I` be the original RGB image; `I'=W(I)` the reconstructed image after wavelet preprocessing; and `I_hat=D_BC7(E_BC7(I'))` the final decoded image. Then

`e_total = I_hat - I = (I' - I) + (I_hat - I') = e_wavelet + e_BC7`.

Thus `MSE_total = MSE_wavelet + MSE_BC7 + 2 mean(e_wavelet * e_BC7)` when the same pixel/channel averaging measure is used. This algebraic identity does **not** prove improved reconstructed quality. Measure all terms on the same RGB domain before making numerical claims.

See code: [src/wavelet.py](https://github.com/hoangnguyen244-aerastro/WaveletBC7-Texture-Compression/blob/565ec67ec80e1a34c68f65a6deb48647ca1d1365/src/wavelet.py).