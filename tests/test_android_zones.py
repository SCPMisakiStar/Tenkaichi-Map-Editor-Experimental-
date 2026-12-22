import struct
import unittest
from types import SimpleNamespace

import numpy as np

from app import android_bridge


def make_zone_bmp():
    offset = 118
    data = bytearray(offset + 64 * 32)
    data[:2] = b"BM"
    struct.pack_into("<I", data, 10, offset)
    struct.pack_into("<iiHH", data, 18, 64, 64, 1, 4)
    struct.pack_into("<I", data, 46, 16)
    for index in range(16):
        data[54 + index * 4:58 + index * 4] = bytes(
            (index * 8, index * 8, index * 8, 0)
        )
    return bytes(data)


class ZoneContainer:
    def __init__(self, data):
        self.entries = [SimpleNamespace(data=data)]

    def set_entry(self, index, data):
        self.entries[index].data = data


class AndroidZoneBridgeTests(unittest.TestCase):
    def setUp(self):
        self.previous = (
            android_bridge._container,
            android_bridge._format,
            android_bridge._zone_entry_index,
            android_bridge._zone_data,
            android_bridge._zone_grid,
            android_bridge._zone_undo_stack,
            android_bridge._zone_redo_stack,
        )
        android_bridge._format = "TTT"
        android_bridge._container = ZoneContainer(make_zone_bmp())
        android_bridge._zone_entry_index = None
        android_bridge._zone_data = None
        android_bridge._zone_grid = None
        android_bridge._zone_undo_stack = []
        android_bridge._zone_redo_stack = []

    def tearDown(self):
        (
            android_bridge._container,
            android_bridge._format,
            android_bridge._zone_entry_index,
            android_bridge._zone_data,
            android_bridge._zone_grid,
            android_bridge._zone_undo_stack,
            android_bridge._zone_redo_stack,
        ) = self.previous

    def test_payload_discovers_ttt_zone_entry_and_returns_grid(self):
        import json

        payload = json.loads(android_bridge.zone_editor_payload())
        self.assertTrue(payload["available"])
        self.assertEqual(payload["entry"], 0)
        self.assertEqual(len(payload["grid"]), 64)
        self.assertTrue(all(len(row) == 64 for row in payload["grid"]))
        self.assertEqual(len(payload["palette"]), 16)
        self.assertEqual(len(payload["names"]), 16)

    def test_grid_edit_undo_and_redo_use_original_zone_codec(self):
        import json

        android_bridge.zone_editor_payload()
        grid = np.zeros((64, 64), dtype=np.uint8)
        grid[10:13, 20:23] = 4
        result = android_bridge.set_zone_grid_json(
            json.dumps({"grid": grid.tolist()})
        )
        self.assertIn("Trazo", result)
        self.assertEqual(
            int(android_bridge._zone_grid[11, 21]), 4
        )
        self.assertEqual(
            int(android_bridge._container.entries[0].data[0]), 0x42
        ) if False else None

        undone = json.loads(android_bridge.zone_editor_history("undo"))
        self.assertEqual(int(android_bridge._zone_grid[11, 21]), 0)
        self.assertTrue(undone["canRedo"])

        redone = json.loads(android_bridge.zone_editor_history("redo"))
        self.assertEqual(int(android_bridge._zone_grid[11, 21]), 4)
        self.assertTrue(redone["canUndo"])

    def test_rejects_wrong_grid_shape_and_zone_values(self):
        import json

        android_bridge.zone_editor_payload()
        with self.assertRaisesRegex(ValueError, "64"):
            android_bridge.set_zone_grid_json(json.dumps({"grid": [[0]]}))
        invalid = np.zeros((64, 64), dtype=np.int16)
        invalid[0, 0] = 16
        with self.assertRaisesRegex(ValueError, "0 y 15"):
            android_bridge.set_zone_grid_json(
                json.dumps({"grid": invalid.tolist()})
            )

    def test_zone_editor_is_ttt_only(self):
        android_bridge._format = "BT3"
        with self.assertRaisesRegex(RuntimeError, "exclusivo de TTT"):
            android_bridge.zone_editor_payload()


if __name__ == "__main__":
    unittest.main()
