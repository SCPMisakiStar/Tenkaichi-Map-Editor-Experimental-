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


    def test_texture_order_transform_round_trips_supported_dimensions(self):
        width, height = 32, 16
        source = bytes((index % 256 for index in range(width * height)))
        encoded = texture_codec._transform_to_bmp_order_inv(
            source, width, height
        )
        decoded = texture_codec._transform_to_bmp_order(
            bytearray(encoded), width, height
        )
        self.assertEqual(decoded, source)

    def test_interlacing_round_trips_multiple_blocks(self):
        source = bytes((index % 256 for index in range(128)))
        encoded = texture_codec._interlacing_inv(source)
        decoded = texture_codec._interlacing(bytearray(encoded))
        self.assertEqual(decoded, source)

    def test_psmct32_dbt_entry_decodes_to_expected_dimensions(self):
        from PIL import Image

        gstex0 = 1 << 26  # 2x1, PSMCT32
        entry = {
            "gstex0": gstex0,
            "tex_data_ptr": 0,
            "tex_data_length": 136,
            "pal_data_ptr": 0,
            "pal_data_length": 0,
        }
        data = bytearray(104)
        data[96:104] = bytes((10, 20, 30, 64, 40, 50, 60, 128))

        image, error = texture_codec._dbt_to_pil(bytes(data), entry)

        self.assertIsNone(error)
        self.assertIsInstance(image, Image.Image)
        self.assertEqual(image.size, (2, 1))


if __name__ == "__main__":
    unittest.main()
