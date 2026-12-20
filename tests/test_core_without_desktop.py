"""Guard against accidental desktop GUI imports from the shared core."""
import builtins
import importlib
import pkgutil
import unittest
from unittest import mock

import app.core


class CoreImportIsolationTests(unittest.TestCase):
    def test_core_modules_import_without_qt_or_opengl(self):
        blocked_roots = ("PyQt5", "PySide", "OpenGL")
        original_import = builtins.__import__

        def guarded_import(name, globals=None, locals=None, fromlist=(), level=0):
            if any(name == root or name.startswith(root + ".") for root in blocked_roots):
                raise AssertionError("Desktop-only dependency imported by core: " + name)
            return original_import(name, globals, locals, fromlist, level)

        module_names = [
            module.name
            for module in pkgutil.walk_packages(app.core.__path__, app.core.__name__ + ".")
        ]
        with mock.patch("builtins.__import__", side_effect=guarded_import):
            for name in module_names:
                importlib.import_module(name)


if __name__ == "__main__":
    unittest.main()
