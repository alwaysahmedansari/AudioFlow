# AudioFlow — bootstrap

Independent GPL-3.0 derivative of [DeepDenoiser by Sayampy](https://github.com/sayampy/deepdenoiser). Our source: https://github.com/alwaysahmedansari/AudioFlow

## Start
1. Upload the contents of this folder to the empty AudioFlow repository, including `.github/workflows/android.yml` and `tools/`. Do not upload only the ZIP itself.
2. Commit to `main` after all files are in place (or run Actions → Android APK → Run workflow afterwards).
3. The workflow downloads a pinned upstream Git commit, preserves the original source and license, applies our patch, tests AI file integrity, attempts to commit the imported source, and builds an installable test APK without EAS credentials. GitHub Actions must be enabled. Repository/org settings must allow the workflow token to write contents if automatic source publication is desired.
4. Open the run's artifacts: `AudioFlow-source` contains corresponding source; `AudioFlow-APK` contains the APK only after a successful build. If source publication is denied, upload the corresponding source manually before distributing binaries.

The imported version preserves the existing AI engine and model assets. It includes revised branding, home, About, a blue/white theme with dark mode, both repositories, disabled inherited analytics and donation prompts. The original author's credit and optional support link remain. New EQ, waveform, batch processing and other audio features are not claimed. Optional model downloads need internet. Full Android build and real device tests are outstanding; signing is for testing only and may not be stable across builds. Do not publish on Play until the licenses, data safety and permission behavior are reviewed.
