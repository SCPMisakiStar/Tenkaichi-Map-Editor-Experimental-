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


## Initial GLES renderer

`app/viewer3d/android_renderer.py` adds `GLES3Renderer`, which consumes
the output of `scene.build(map_data)` and an injected OpenGL ES 3 function
provider. It does not import Qt or PyOpenGL. The Android host must:

1. Create and make current an EGL/OpenGL ES 3.0 context.
2. Provide GLES 3 functions/constants through the `gl` argument.
3. Build the map scene with `app.viewer3d.scene.build()` and call
   `renderer.set_scene(scene)`.
4. Call `renderer.resize(width, height)` on surface size changes and
   `renderer.render()` on each frame.
5. Forward touch deltas to `orbit_touch`, `pan_touch`, and `pinch_zoom`.
6. Call `renderer.release()` while the EGL context is still current.

The initial renderer draws opaque and alpha geometry, decoded textures,
vertex colors, the grid, collision edges and map limits. It is an initial
functional backend, not yet a complete replacement for every desktop overlay:
water, particles, clouds, object animation, labels, edit handles, selection
overlays, and advanced lighting still need dedicated GLES passes. The
`wireframe` flag is reserved; polygon mode is not part of OpenGL ES 3.0.

The automated renderer test uses a fake GLES API to verify resource setup and
draw submission. It does not replace testing on physical Android devices or
shader compilation by a device's real GLES driver.
