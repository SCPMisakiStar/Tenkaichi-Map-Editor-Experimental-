from PIL import Image

def render(index_bytes, pal_bytes, width, height, psp_alpha, bpp=8):
    indices = index_bytes
    palette = pal_bytes
    alpha_scale = 2 if psp_alpha else 1
    colors = [
        (palette[i * 4], palette[i * 4 + 1], palette[i * 4 + 2],
         min(255, palette[i * 4 + 3] * alpha_scale))
        for i in range(len(palette) // 4)
    ]
    if not colors:
        raise ValueError("empty palette")
    row_bytes = width // 2 if bpp == 4 else width
    if row_bytes == 0 or height == 0:
        raise ValueError(f"invalid dimensions {width}x{height}")
    if len(indices) < row_bytes * height:
        raise ValueError(f"index too short: {len(indices)} < {row_bytes * height}")

    pixels = [(0, 0, 0, 0)] * (width * height)

    def put(index, y, x_byte):
        value = indices[index]
        if bpp == 4:
            x = x_byte * 2
            pixels[y * width + x] = colors[value & 15]
            pixels[y * width + x + 1] = colors[(value >> 4) & 15]
        else:
            pixels[y * width + x_byte] = colors[value % len(colors)]

    if row_bytes % 16 != 0 or height % 8 != 0:
        for y in range(height):
            for x_byte in range(row_bytes):
                put(y * row_bytes + x_byte, y, x_byte)
    else:
        index = 0
        for block_y in range(0, height, 8):
            for block_x in range(0, row_bytes, 16):
                for row in range(8):
                    for column in range(16):
                        put(index, block_y + row, block_x + column)
                        index += 1

    image = Image.new("RGBA", (width, height))
    image.putdata(pixels)
    return image
