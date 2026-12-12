# AudioFlow

Independent Android audio enhancement app, derived from [DeepDenoiser by Sayampy](https://github.com/sayampy/deepdenoiser).

## Original work
DeepDenoiser's native media pipeline, AI inference, audio/video denoising, live recording, export and model management are inherited. The bundled DeepFilterNet3 and optional DPDFNet/GTCRN models are credited to their respective authors. See original README in `docs/UPSTREAM-README.md`, model metadata, dependency notices and `LICENSE`.

## AudioFlow changes — 0.1.0 development preview
- Separate Android application ID, name and icon.
- Blue/white Material-inspired palette, refreshed home and About screens; system light/dark appearance and optional dynamic colors remain available.
- Both project links, explicit attribution and original author support link.
- Inherited analytics calls disabled; donation prompts and automatic upstream updates disabled by default.
- GitHub Actions import, integrity checks and Android APK build without EAS credentials.

No new denoising algorithm, equalizer, waveform editor or batch export is claimed in this version. Native device and listening tests are still required. Optional model downloads need a network connection.

## Source and license
Upstream revision: `3449a75316998d494d7f91731fe58759b2053968`. Modified files and original sources are provided under GPL-3.0, with original copyright and third-party notices retained. See `LICENSE` and `docs/UPSTREAM-PRIVACY.md`. Verify individual model/dependency redistribution obligations before public release. This derivative is not endorsed by Sayampy.

## Build
See Actions → Android APK. A successful run provides the test APK and corresponding source. The APK is a development preview, not a Play Store release.

AudioFlow: https://github.com/alwaysahmedansari/AudioFlow
