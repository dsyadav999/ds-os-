# DS OS — P4x development source

**Independent experimental phone-only fork of iDroid** (https://github.com/tiann/iDroid).
Upstream source revision: `ba9392839b32bf7d3bdb9ae7e7fe4bf3bf8df14f`. Upstream authors retain their copyright and the original license terms, including the third-party notices. Read LICENSE, TRADEMARKS.md, CONTRIBUTING.md and README-UPSTREAM.md. This is not an official iDroid release, is not endorsed by Apple or the upstream project, and contains no Apple firmware bundle or new Apple assets.

## What changed

- Android application identity: `com.ds.os` (independent install, not an update to upstream).
- Original DS icon and short static boot emblem in place of upstream branding. Upstream source, original notices, and guest helper names remain identified for attribution.
- Phone-only selection: only iPhone guest is selectable; do not start the other guest types. Their upstream implementation is retained as source to avoid breaking shared infrastructure.
- Default quality: 360 logical points at 2×, a 60 Hz refresh cap. On a P4x 1080 × 2400 screen this is 720 × 1600, 1,152,000 pixels vs 2,592,000 at 3× (55.6% fewer). The actual runtime and GPU may spend time elsewhere, so this is not a promised FPS improvement.
- One-tap **Settings → Display and graphics → P4x balanced profile** resets these three settings, with next-boot application. Existing quality, size, AUTO/30/60 Hz choices and device checks remain available.
- Disable the upstream application's automatic APK update offer and remove its update controls; upstream links are reference links only.
- Read-only local ADB diagnostic collector, test for display defaults, and normal upstream GPU feature floor and fallback behavior retained. No forced unsupported Mali features, thermal override, root, overclock, or device-wide Android configuration changes were added.

This repository includes the upstream firmware preparation source, kernel implementation, runtime components, build scripts, patches and tests. No proprietary firmware, keys, build output or generated guest runtime is provided. The guest version is the one supported by this upstream revision, iOS 27.2.1; do not substitute a different firmware build just to claim a newer version. Actual iOS firmware is separately offered by Apple; respect its license.

## First: test the original on your Realme P4x

In a recent upstream app using the same controls, try Display and graphics:
- Interface size: 360 pt.
- Rendering quality: 2×.
- Refresh rate: 60 Hz.
- Use the default GPU driver selection and automatic capability checks.
- Save and restart the guest from the in-app shutdown option; reopen the app.
- Check boot completion, touch response, 10 minutes of navigation, scrolling and heat.
- If 60 Hz is unstable, compare at 30 Hz. If stable, test 3× separately to see whether resolution actually limits performance.

This is more efficient than building a fork before confirming whether the P4x's Vulkan driver can render the guest. If setup says unsupported, do not force a driver feature or disable a capability check. Keep your normal Android launcher and recovery path.

## Build this source

The original project is not a Gradle launcher. It builds native C++, Go, Rust and guest code plus a plain Java Android app using command line SDK utilities. See docs/building.md and gpu/README.md for the complete upstream prerequisites, including macOS/Xcode (guest components), Android SDK 37, NDK 29, JDK, Go, CMake/Ninja and Rust. A Windows-only Android Studio installation is not a complete toolchain for the full GPU build.

On a supported build machine, set ANDROID_HOME and ANDROID_NDK and run the following from a compatible shell:

```sh
scripts/gpu-sources.sh
scripts/build-gpu.sh
scripts/build.sh
scripts/build-camera.sh
scripts/build-audio.sh
scripts/build-dns.sh
scripts/build-installer.sh
scripts/build-location.sh
scripts/build-apk.sh
```

The last command packages existing component build output and creates the APK at `build/apk/idroid.apk` (historical script filename; app is named DS OS and package is com.ds.os). Inspect warnings for missing components; the GPU build is essential to attempt smooth rendering. Do not run the original demo/deployment script casually: it can change global Android settings. To install the separately built debug APK, use Android Studio's device tools or your authorized ADB connection.

No prebuilt APK is included. The new Android identity has separate app-private storage and will need its own guest setup; do not delete your existing iDroid installation until you have backed up anything you need. Allow roughly 50 GB of free storage for a guest installation; a second installation can need additional space.

## Diagnose instead of guessing

On your Windows PC with Python 3, ADB on PATH and your authorized phone connected:

```bat
python scripts\ds-p4x-diagnostics.py --upstream
```

Use the option above for original iDroid; omit `--upstream` to collect from DS OS. The script reads device model, OS, memory, display, temperature and the app's GPU/boot logs where Android permits. If run-as fails with a release build, use the app's own Settings → Feedback and diagnostics → Share logs. Review the files for personal information before sharing. Nothing is sent automatically. It does not alter phone settings, firmware, installed apps or user data.

## Validation

Passed in this environment:
- Compiled the unchanged upstream PhoneDisplay unit test and new DsProfileTest with the local Java compiler, targeting Java 8 language and class format. Both executed successfully.
- Android resource translation consistency check and all seven translation-tool unit tests.
- XML structure, application identity, JNI naming and ZIP integrity checks.

Not tested: full Android SDK build, Xcode/NDK/Rust guest and GPU builds, APK installation, GPU driver acceptance, real guest boot, sustained FPS or thermals. The P4x-specific Vulkan patch cannot be justified until a real-device probe identifies a failing capability or operation. Android is still the host operating system. Stability and complete iOS feature parity are not guaranteed.
