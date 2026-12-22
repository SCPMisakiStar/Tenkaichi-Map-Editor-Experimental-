"""ctypes binding to Android's native OpenGL ES 3.0 library.

Only instantiate this class from a GLSurfaceView.Renderer callback, while its
EGL context is current. It intentionally avoids PyOpenGL and Qt.
"""
from __future__ import annotations

import ctypes


class AndroidGLES3:
    GL_FALSE = 0
    GL_NO_ERROR = 0
    GL_TRUE = 1
    GL_VERTEX_SHADER = 0x8B31
    GL_FRAGMENT_SHADER = 0x8B30
    GL_COMPILE_STATUS = 0x8B81
    GL_LINK_STATUS = 0x8B82
    GL_INFO_LOG_LENGTH = 0x8B84
    GL_DEPTH_TEST = 0x0B71
    GL_LEQUAL = 0x0203
    GL_ARRAY_BUFFER = 0x8892
    GL_ELEMENT_ARRAY_BUFFER = 0x8893
    GL_STATIC_DRAW = 0x88E4
    GL_FLOAT = 0x1406
    GL_TEXTURE_2D = 0x0DE1
    GL_RGBA = 0x1908
    GL_UNSIGNED_BYTE = 0x1401
    GL_UNSIGNED_INT = 0x1405
    GL_TEXTURE0 = 0x84C0
    GL_UNPACK_ALIGNMENT = 0x0CF5
    GL_TEXTURE_WRAP_S = 0x2802
    GL_TEXTURE_WRAP_T = 0x2803
    GL_REPEAT = 0x2901
    GL_TEXTURE_MIN_FILTER = 0x2801
    GL_TEXTURE_MAG_FILTER = 0x2800
    GL_NEAREST = 0x2600
    GL_LINEAR = 0x2601
    GL_LINEAR_MIPMAP_LINEAR = 0x2703
    GL_TRIANGLES = 0x0004
    GL_LINES = 0x0001
    GL_BLEND = 0x0BE2
    GL_SRC_ALPHA = 0x0302
    GL_ONE_MINUS_SRC_ALPHA = 0x0303
    GL_CULL_FACE = 0x0B44
    GL_COLOR_BUFFER_BIT = 0x4000
    GL_DEPTH_BUFFER_BIT = 0x0100

    _UINT = ctypes.c_uint
    _INT = ctypes.c_int
    _SIZE = ctypes.c_ssize_t
    _PTR = ctypes.c_void_p
    _FLOAT = ctypes.c_float

    def __init__(self):
        self.lib = ctypes.CDLL("libGLESv3.so")
        self._functions = {}

    def _fn(self, name, restype, argtypes):
        fn = self._functions.get(name)
        if fn is None:
            fn = getattr(self.lib, name)
            fn.restype = restype
            fn.argtypes = argtypes
            self._functions[name] = fn
        return fn

    def glCreateShader(self, shader_type):
        return self._fn("glCreateShader", self._UINT, [self._UINT])(shader_type)

    def glShaderSource(self, shader, source):
        encoded = source.encode("utf-8")
        strings = (ctypes.c_char_p * 1)(encoded)
        self._fn("glShaderSource", None, [self._UINT, self._INT,
              ctypes.POINTER(ctypes.c_char_p), self._PTR])(
                  shader, 1, strings, None)

    def _get_log(self, name, obj):
        length = self._INT()
        get_iv = self._fn(name.replace("InfoLog", "iv"), None,
                          [self._UINT, self._UINT, ctypes.POINTER(self._INT)])
        get_iv(obj, self.GL_INFO_LOG_LENGTH, ctypes.byref(length))
        size = max(1, min(length.value, 65536))
        output = ctypes.create_string_buffer(size)
        written = self._INT()
        self._fn(name, None, [self._UINT, self._INT,
              ctypes.POINTER(self._INT), ctypes.c_char_p])(
                  obj, size, ctypes.byref(written), output)
        return output.value.decode("utf-8", "replace")

    def glGetShaderInfoLog(self, shader):
        return self._get_log("glGetShaderInfoLog", shader)

    def glGetProgramInfoLog(self, program):
        return self._get_log("glGetProgramInfoLog", program)

    def glCompileShader(self, shader):
        self._fn("glCompileShader", None, [self._UINT])(shader)

    def glGetShaderiv(self, shader, pname):
        value = self._INT()
        self._fn("glGetShaderiv", None, [self._UINT, self._UINT,
              ctypes.POINTER(self._INT)])(shader, pname, ctypes.byref(value))
        return value.value

    def glCreateProgram(self):
        return self._fn("glCreateProgram", self._UINT, [])()

    def glAttachShader(self, program, shader):
        self._fn("glAttachShader", None, [self._UINT, self._UINT])(program, shader)

    def glLinkProgram(self, program):
        self._fn("glLinkProgram", None, [self._UINT])(program)

    def glGetProgramiv(self, program, pname):
        value = self._INT()
        self._fn("glGetProgramiv", None, [self._UINT, self._UINT,
              ctypes.POINTER(self._INT)])(program, pname, ctypes.byref(value))
        return value.value

    def glDeleteShader(self, shader):
        self._fn("glDeleteShader", None, [self._UINT])(shader)

    def glDeleteProgram(self, program):
        self._fn("glDeleteProgram", None, [self._UINT])(program)

    def glGetUniformLocation(self, program, name):
        return self._fn("glGetUniformLocation", self._INT,
                        [self._UINT, ctypes.c_char_p])(program, name.encode())

    def glEnable(self, value):
        self._fn("glEnable", None, [self._UINT])(value)

    def glDisable(self, value):
        self._fn("glDisable", None, [self._UINT])(value)

    def glDepthFunc(self, value):
        self._fn("glDepthFunc", None, [self._UINT])(value)

    def glClearColor(self, r, g, b, a):
        self._fn("glClearColor", None, [self._FLOAT] * 4)(r, g, b, a)

    def glClear(self, mask):
        self._fn("glClear", None, [self._UINT])(mask)

    def glGetError(self):
        """Devuelve y consume el siguiente código de error GLES."""
        return self._fn("glGetError", self._UINT, [])()

    def glViewport(self, x, y, width, height):
        self._fn("glViewport", None, [self._INT] * 4)(x, y, width, height)

    def _gen(self, name, count):
        values = (self._UINT * count)()
        self._fn(name, None, [self._INT, ctypes.POINTER(self._UINT)])(
            count, values)
        return values[0] if count == 1 else list(values)

    def glGenBuffers(self, count):
        return self._gen("glGenBuffers", count)

    def glGenVertexArrays(self, count):
        return self._gen("glGenVertexArrays", count)

    def glGenTextures(self, count):
        return self._gen("glGenTextures", count)

    def _delete(self, name, values):
        values = list(values)
        if not values:
            return
        array = (self._UINT * len(values))(*values)
        self._fn(name, None, [self._INT, ctypes.POINTER(self._UINT)])(
            len(values), array)

    def glDeleteBuffers(self, count, values):
        self._delete("glDeleteBuffers", values)

    def glDeleteVertexArrays(self, count, values):
        self._delete("glDeleteVertexArrays", values)

    def glDeleteTextures(self, count, values):
        self._delete("glDeleteTextures", values)

    def glBindVertexArray(self, value):
        self._fn("glBindVertexArray", None, [self._UINT])(value)

    def glBindBuffer(self, target, value):
        self._fn("glBindBuffer", None, [self._UINT, self._UINT])(target, value)

    def _data_pointer(self, data):
        if data is None:
            return None, None
        if isinstance(data, (bytes, bytearray)):
            holder = ctypes.create_string_buffer(data)
            return holder, ctypes.cast(holder, self._PTR)
        pointer = data.ctypes.data_as(self._PTR)
        return None, pointer

    def glBufferData(self, target, size, data, usage):
        holder, pointer = self._data_pointer(data)
        self._fn("glBufferData", None, [self._UINT, self._SIZE, self._PTR,
              self._UINT])(target, size, pointer, usage)

    def glEnableVertexAttribArray(self, index):
        self._fn("glEnableVertexAttribArray", None, [self._UINT])(index)

    def glVertexAttribPointer(self, index, size, kind, normalized, stride, pointer):
        self._fn("glVertexAttribPointer", None, [self._UINT, self._INT,
              self._UINT, self._UINT, self._INT, self._PTR])(
                  index, size, kind, normalized, stride, pointer)

    def glBindTexture(self, target, texture):
        self._fn("glBindTexture", None, [self._UINT, self._UINT])(target, texture)

    def glPixelStorei(self, pname, value):
        self._fn("glPixelStorei", None, [self._UINT, self._INT])(pname, value)

    def glTexImage2D(self, target, level, internal, width, height, border,
                     fmt, kind, pixels):
        holder, pointer = self._data_pointer(pixels)
        self._fn("glTexImage2D", None, [self._UINT, self._INT, self._INT,
              self._INT, self._INT, self._INT, self._UINT, self._UINT,
              self._PTR])(target, level, internal, width, height, border,
                           fmt, kind, pointer)

    def glGenerateMipmap(self, target):
        self._fn("glGenerateMipmap", None, [self._UINT])(target)

    def glTexParameteri(self, target, pname, value):
        self._fn("glTexParameteri", None, [self._UINT, self._UINT,
              self._INT])(target, pname, value)

    def glActiveTexture(self, texture):
        self._fn("glActiveTexture", None, [self._UINT])(texture)

    def glUseProgram(self, program):
        self._fn("glUseProgram", None, [self._UINT])(program)

    def glUniformMatrix4fv(self, location, count, transpose, value):
        pointer = value.ctypes.data_as(self._PTR)
        self._fn("glUniformMatrix4fv", None, [self._INT, self._INT,
              self._UINT, self._PTR])(location, count, transpose, pointer)

    def glUniform1i(self, location, value):
        self._fn("glUniform1i", None, [self._INT, self._INT])(location, value)

    def glUniform1f(self, location, value):
        self._fn("glUniform1f", None, [self._INT, self._FLOAT])(location, value)

    def glUniform2f(self, location, x, y):
        self._fn("glUniform2f", None, [self._INT, self._FLOAT,
              self._FLOAT])(location, x, y)

    def glUniform3f(self, location, x, y, z):
        self._fn("glUniform3f", None, [self._INT, self._FLOAT,
              self._FLOAT, self._FLOAT])(location, x, y, z)

    def glUniform4f(self, location, x, y, z, w):
        self._fn("glUniform4f", None, [self._INT, self._FLOAT,
              self._FLOAT, self._FLOAT, self._FLOAT])(location, x, y, z, w)

    def glDepthMask(self, enabled):
        self._fn("glDepthMask", None, [ctypes.c_ubyte])(enabled)

    def glBlendFunc(self, source, destination):
        self._fn("glBlendFunc", None, [self._UINT, self._UINT])(
            source, destination)

    def glDrawElements(self, mode, count, kind, offset):
        self._fn("glDrawElements", None, [self._UINT, self._INT,
              self._UINT, self._PTR])(mode, count, kind, offset)

    def glLineWidth(self, width):
        self._fn("glLineWidth", None, [self._FLOAT])(width)

    def glLineWindth(self, width):
        """Alias compatible con el nombre mal escrito usado por builds anteriores."""
        self.glLineWidth(width)

    def gifLineWindth(self, width):
        """Alias legado; delega en la llamada GLES correcta."""
        self.glLineWidth(width)

    def glDrawArrays(self, mode, first, count):
        self._fn("glDrawArrays", None, [self._UINT, self._INT,
              self._INT])(mode, first, count)
