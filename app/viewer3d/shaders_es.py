"""OpenGL ES 3.0 shader sources for the Android renderer.

Kept separate from the desktop GLSL 3.30 sources in glview.py.
"""
MESH_VERTEX = """#version 300 es
precision highp float;
layout(location = 0) in vec3 aPos;
layout(location = 1) in vec2 aUV;
layout(location = 2) in vec4 aCol;
uniform mat4 uMVP;
uniform vec3 uOffset;
uniform vec2 uUV;
out vec2 vUV;
out vec4 vCol;
out vec3 vWorld;
void main() {
    vUV = aUV + uUV;
    vCol = aCol;
    vWorld = aPos + uOffset;
    gl_Position = uMVP * vec4(aPos + uOffset, 1.0);
}
"""

MESH_FRAGMENT = """#version 300 es
precision highp float;
in vec2 vUV;
in vec4 vCol;
in vec3 vWorld;
uniform sampler2D uTex;
uniform vec4 uTint;
uniform int uUseTex;
uniform int uUseCol;
uniform int uUseAlpha;
uniform float uGanancia;
uniform int uUseFade;
uniform vec3 uEye;
uniform vec2 uFade;
out vec4 oFrag;
void main() {
    vec4 c = uTint;
    if (uUseTex == 1) c *= texture(uTex, vUV);
    if (uUseCol == 1) c.rgb *= vCol.rgb * uGanancia;
    if (uUseAlpha == 1) c.a *= vCol.a;
    if (uUseFade == 1)
        c.a *= smoothstep(uFade.x, uFade.y, distance(vWorld, uEye));
    if (uUseFade == 2)
        c.a *= 1.0 - smoothstep(uFade.x, uFade.y, distance(vWorld, uEye));
    if (c.a < 0.02) discard;
    oFrag = c;
}
"""

LINE_VERTEX = """#version 300 es
precision highp float;
layout(location = 0) in vec3 aPos;
uniform mat4 uMVP;
uniform float uPointSize;
void main() {
    gl_Position = uMVP * vec4(aPos, 1.0);
    gl_PointSize = uPointSize;
}
"""

LINE_FRAGMENT = """#version 300 es
precision highp float;
uniform vec4 uColor;
out vec4 oFrag;
void main() { oFrag = uColor; }
"""
