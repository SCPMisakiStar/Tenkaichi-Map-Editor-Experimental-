# Android application shell

The Android target is a native Kotlin activity with a GLSurfaceView configured
for OpenGL ES 3.0. Chaquopy embeds Python 3.13 so the existing BT3/TTT parser,
texture decoder, scene builder, and NumPy-based renderer can be reused.

## Current application flow

1. The activity starts the embedded Python runtime.
2. Bundled app/assets files are copied into the app-private files directory.
3. Android's Storage Access Framework lets the user choose a map file.
4. The selected document is copied into the app cache.
5. app.core.formato.abrir() detects and parses the BT3/TTT container.
6. app.viewer3d.scene.build() creates the shared 3D scene.
7. GLES3Renderer uploads geometry and textures while the EGL context is current.
8. Touch input controls orbit, pan, and zoom.

The current Android UI exposes map opening, camera recentering, grid visibility,
and collision visibility. The desktop PyQt5 interface remains separate and
unchanged.

## Build

Requirements on the build computer:

- JDK 17
- Android SDK platform 36 and build-tools 36.0.0
- Gradle 8.13
- Python 3.13 for Chaquopy

From the repository root:

```sh
gradle :androidApp:assembleDebug
```

The debug APK is generated at:

androidApp/build/outputs/apk/debug/androidApp-debug.apk

GitHub Actions also builds the debug APK and publishes it as the artifact
tenkaichi-map-editor-android-debug when the Android workflow succeeds.

## Android Python dependencies

The desktop/core environment pins NumPy 2.1.3. The Chaquopy Android package
index currently provides a stable NumPy 1.26.2 wheel for this Python/ABI
combination, so the Android target uses NumPy 1.26.2 and Pillow 11.0.0.
The shared core code should continue to be tested against both environments.

## Current limitations

- Initial target ABIs: arm64-v8a and x86_64.
- Android API minimum: 24.
- The renderer requires an OpenGL ES 3.0-capable device.
- Parsing currently runs on the GL thread; large maps may temporarily pause
  frame updates. Move parsing to a worker and marshal only GPU uploads to the
  GL thread before production use.
- The viewport currently draws the main map geometry, textures, grid, collision
  edges, and map limits. Advanced effects and desktop editing panels are not
  yet ported.
- A successful CI APK build does not replace runtime tests on a physical device.