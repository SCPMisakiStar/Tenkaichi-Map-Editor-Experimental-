import os
import tempfile
import unittest
from pathlib import Path

from app.core import platform_paths, recursos, settings


class PlatformPathsTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.previous_data = os.environ.get("TENKAICHI_MAP_EDITOR_DATA_DIR")
        self.previous_resource = os.environ.get("TENKAICHI_MAP_EDITOR_RESOURCE_DIR")
        self.previous_config = os.environ.get("TENKAICHI_MAP_EDITOR_CONFIG")
        os.environ.pop("TENKAICHI_MAP_EDITOR_DATA_DIR", None)
        os.environ.pop("TENKAICHI_MAP_EDITOR_RESOURCE_DIR", None)
        os.environ.pop("TENKAICHI_MAP_EDITOR_CONFIG", None)
        platform_paths.configure_data_dir(None)
        platform_paths.configure_resource_dir(None)

    def tearDown(self):
        platform_paths.configure_data_dir(None)
        platform_paths.configure_resource_dir(None)
        for key, value in (
            ("TENKAICHI_MAP_EDITOR_DATA_DIR", self.previous_data),
            ("TENKAICHI_MAP_EDITOR_RESOURCE_DIR", self.previous_resource),
            ("TENKAICHI_MAP_EDITOR_CONFIG", self.previous_config),
        ):
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        self.temp_dir.cleanup()

    def test_runtime_can_supply_private_data_directory(self):
        private_dir = Path(self.temp_dir.name) / "private"
        platform_paths.configure_data_dir(private_dir)
        self.assertEqual(platform_paths.data_dir(), private_dir)

    def test_resource_override_is_used_by_legacy_helpers(self):
        resource_dir = Path(self.temp_dir.name) / "resources"
        platform_paths.configure_resource_dir(resource_dir)
        self.assertEqual(Path(recursos.base()), resource_dir)
        self.assertEqual(Path(recursos.assets("maps")), resource_dir / "assets" / "maps")

    def test_settings_use_configured_data_directory(self):
        data_dir = Path(self.temp_dir.name) / "app-data"
        platform_paths.configure_data_dir(data_dir)
        self.assertTrue(settings.set_value("language", "es"))
        self.assertEqual(settings.get_value("language"), "es")
        self.assertTrue((data_dir / "settings.json").is_file())


if __name__ == "__main__":
    unittest.main()
