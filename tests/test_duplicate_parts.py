import struct
import unittest
from types import SimpleNamespace

from app.core.duplicate import duplicate_bt3, duplicate_ttt


class DuplicatePartsTests(unittest.TestCase):
    def test_ttt_duplicates_display_list_record_group_table_and_sp1_refs(self):
        data = bytearray(512)
        struct.pack_into("<i", data, 8, 1)
        struct.pack_into("<i", data, 36, 96)
        struct.pack_into("<2i", data, 96, 1, 112)
        struct.pack_into("<i", data, 112, 128)
        struct.pack_into("<8i", data, 128, 11, 8, 200, 0, 22, 208, 33, 0)
        data[200:208] = b"DISPLAY!"
        struct.pack_into("<3i", data, 240, 0, 1, 280)
        struct.pack_into("<i", data, 280, 128)

        part = SimpleNamespace(
            group=0, index=0, record_off=128, dl_off=200, dl_size=8,
            end_off=208,
        )
        group = SimpleNamespace(n_parts=1, parts=[part])
        sub = SimpleNamespace(offset=240, refs=[128])
        model = SimpleNamespace(
            data=bytes(data),
            header=SimpleNamespace(n_parts=1, off_groups=96),
            groups=[group],
            sp1=[SimpleNamespace(subs=[sub])],
            groups=[group],
        )

        edited, clone_ids = duplicate_ttt(bytes(data), model, [part])
        result = bytearray(edited)
        self.assertEqual(struct.unpack_from("<i", result, 8)[0], 2)
        self.assertEqual(struct.unpack_from("<i", result, 96)[0], 2)
        pointer_table = struct.unpack_from("<i", result, 100)[0]
        first, second = struct.unpack_from("<2i", result, pointer_table)
        self.assertEqual(first, 128)
        self.assertNotEqual(second, 128)
        self.assertEqual(struct.unpack_from("<i", result, 244)[0], 2)
        refs_offset = struct.unpack_from("<i", result, 248)[0]
        self.assertEqual(struct.unpack_from("<2i", result, refs_offset), (128, second))
        copied_dl = struct.unpack_from("<i", result, second + 8)[0]
        self.assertEqual(result[copied_dl:copied_dl + 8], b"DISPLAY!")
        self.assertEqual(clone_ids, [("TTT", 0, 1)])

    def test_bt3_duplicates_inline_subgroup_record_and_part_metadata(self):
        data = bytearray(512)
        struct.pack_into("<i", data, 40, 1)
        struct.pack_into("<i", data, 44, 40)
        struct.pack_into("<HHI", data, 120, 0, 1, 140 >> 2)
        struct.pack_into("<2I", data, 128, 0, 0)
        struct.pack_into("<I", data, 144, 0x12345678)
        struct.pack_into("<I", data, 148, 64 >> 2)
        struct.pack_into("<I", data, 152, 0)
        data[64:80] = b"VIF-DATA-1234567"
        data[160:176] = bytes(range(16))
        struct.pack_into("<H", data, 220, 2)
        struct.pack_into("<I", data, 224, 280 >> 2)
        struct.pack_into("<2I", data, 280, 140 >> 2, 0xFFFFFFFF)

        part = SimpleNamespace(
            group=0, subgroup=0, local=0, index=0, gindex=0,
            record_off=140, dl_off=64, dl_size=16,
        )
        subgroup = SimpleNamespace(
            group=0, index=0, offset=120, n_parts=1, ptr_list=140,
        )
        sub = SimpleNamespace(offset=220, refs=[140, -1])
        model = SimpleNamespace(
            data=bytes(data),
            header=SimpleNamespace(n_parts=1),
            parts=[part], subgroups=[subgroup],
            sp1=[SimpleNamespace(subs=[sub])],
            part_bytes=bytes(range(16)),
        )

        edited, clone_ids = duplicate_bt3(bytes(data), model, [part])
        result = bytearray(edited)
        self.assertEqual(struct.unpack_from("<i", result, 40)[0], 2)
        self.assertEqual(struct.unpack_from("<H", result, 122)[0], 2)
        new_list = struct.unpack_from("<I", result, 124)[0] << 2
        self.assertEqual(result[new_list:new_list + 3], bytes(3))
        self.assertEqual(int.from_bytes(result[new_list + 16:new_list + 19], "little"), 1)
        copied_dl = struct.unpack_from("<I", result, new_list + 24)[0] << 2
        self.assertEqual(result[copied_dl:copied_dl + 16], b"VIF-DATA-1234567")
        self.assertEqual(struct.unpack_from("<H", result, 220)[0], 3)
        refs_offset = struct.unpack_from("<I", result, 224)[0] << 2
        first_ref, sentinel_ref, second_ref = struct.unpack_from("<3I", result, refs_offset)
        self.assertEqual(first_ref << 2, 140)
        self.assertEqual(sentinel_ref, 0xFFFFFFFF)
        self.assertEqual(second_ref << 2, new_list + 16)
        metadata_offset = struct.unpack_from("<i", result, 44)[0] << 2
        self.assertEqual(result[metadata_offset + 1], result[metadata_offset])
        self.assertEqual(clone_ids, [("BT3", 0, 1)])


if __name__ == "__main__":
    unittest.main()
