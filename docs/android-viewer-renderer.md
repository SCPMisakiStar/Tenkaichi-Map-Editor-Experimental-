# Android viewer renderer preparation

## Reusable CPU-side modules

The following modules are renderer-independent and can be used by a mobile
frontend:

- `app/viewer3d/scene.py`: builds the render scene, decoded texture references,
  triangle indices, collision overlays, bounds and grid data.
- `app/viewer3d/picking.py`: ray construction and CPU triangle picking.
- `app/viewer3d/camera.py`: projection and view matrices shared by renderers.

The desktop widget `app/viewer3d/glview.py` remains a PyQt5
`QOpenGLWidget` using PyOpenGL. It is intentionally not imported by Android.

## OpenGL ES shader baseline

`app/viewer3d/shaders_es.py` contains equivalent initial mesh and line shader
variants for OpenGL ES 3.0. They use GLSL ES 3.00 declarations and explicit
floating-point precision. The existing desktop GLSL 3.30 strings are not
modified.

This is a shader compatibility baseline, not yet a complete Android renderer.
The Android frontend still needs a context owner, GPU resource lifecycle,
buffer/texture upload, draw ordering, touch gesture mapping, and device testing.
Some desktop features (notably text overlays and less common effects) still
need individual ES implementations.

## Validation

Run:

```sh
python -m unittest discover -s tests -p 'test_viewer_android_primitives.py'
```

These tests validate CPU camera math (including homogeneous-coordinate view
transforms), importability of scene/picking, and shader source declarations. They do not compile shaders on a real OpenGL ES driver.
