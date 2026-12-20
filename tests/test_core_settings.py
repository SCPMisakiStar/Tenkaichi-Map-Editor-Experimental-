import json
import os
import tempfile
import unittest
from pathlib import Path

from app.core import settings


class SettingsTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.config_file = Path(self.temp_dir.name) / "nested" / "settings.json"
        self.previous = os.environ.get("TENKAICHI_MAP_EDITOR_CONFIG")
        os.environ["TENKAICHI_MAP_EDITOR_CONFIG"] = str(self.config_file)

    def tearDown(self):
        if self.previous is None:
            os.environ.pop("TENKAICHI_MAP_EDITOR_CONFIG", None)
        else:
            os.environ["TENKAICHI_MAP_EDITOR_CONFIG"] = self.previous
        self.temp_dir.cleanup()

    def test_setting_is_saved_and_reloaded(self):
        self.assertTrue(settings.set_value("idioma", "en"))
        self.assertEqual(settings.get_value("idioma"), "en")
        self.assertEqual(json.loads(self.config_file.read_text())["idioma"], "en")

    def test_missing_setting_returns_default(self):
        self.assertEqual(settings.get_value("missing", "fallback"), "fallback")


if __name__ == "__main__":
    unittest.main()
