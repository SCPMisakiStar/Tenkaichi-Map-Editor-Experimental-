import struct
import unittest

from app.core.BT3 import texture_codec


class Bt3TextureCodecHelpersTests(unittest.TestCase):
    def test_psm_and_dimensions_are_read_from_gstex0(self):
        gstex0 = (5 << 26) | (6 << 30) | (19 << 20)
        self.assertEqual(texture_codec._psm(gstex0), 19)
        self.assertEqual(texture_codec._tex0_wh(gstex0), (32, 64))

    def test_dbt_raw_offset_includes_container_header(self):
        self.assertEqual(texture_codec._raw_offset(0), 96)
        self.assertEqual(texture_codec._raw_offset(7), 124)

    def test_dbt_extract_raw_excludes_block_headers_and_tail(self):
        data = bytes(range(256))
        extracted = texture_codec._dbt_extract_raw(data, 0, 160)
        self.assertEqual(extracted, data[96:128])

    def test_dbt_header_reads_texture_count_and_table_pointer(self):
        data = struct.pack("<ii", 3, 12)
        self.assertEqual(
            texture_codec._dbt_header(data),
            {"image_count": 3, "image_table_ptr": 12},
        )


if __name__ == "__main__":
    unittest.main()
