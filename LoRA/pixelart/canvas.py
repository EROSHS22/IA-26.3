"""Lienzo de pixel art en baja resolución que se guarda como PNG escalado, sin dependencias externas."""
import math
import struct
import zlib


class PixelCanvas:
    def __init__(self, width, height, fill_color=(0, 0, 0)):
        self.width = width
        self.height = height
        self.pixels = [[fill_color] * width for _ in range(height)]

    def contains(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def get_pixel(self, x, y):
        return self.pixels[y][x]

    def set_pixel(self, x, y, color):
        if self.contains(x, y):
            self.pixels[y][x] = color

    def fill_rect(self, x, y, width, height, color):
        for row in range(y, y + height):
            for column in range(x, x + width):
                self.set_pixel(column, row, color)

    def draw_rect_outline(self, x, y, width, height, color):
        self.fill_rect(x, y, width, 1, color)
        self.fill_rect(x, y + height - 1, width, 1, color)
        self.fill_rect(x, y, 1, height, color)
        self.fill_rect(x + width - 1, y, 1, height, color)

    def fill_rounded_rect(self, x, y, width, height, paint, radius=2):
        """paint es un color o una función (x, y) -> color, para pintar texturas."""
        for row in range(height):
            for column in range(width):
                pixel_x, pixel_y = x + column, y + row
                if _is_outside_corner(column, row, width, height, radius) or not self.contains(pixel_x, pixel_y):
                    continue
                self.pixels[pixel_y][pixel_x] = paint(pixel_x, pixel_y) if callable(paint) else paint

    def fill_ellipse(self, center_x, center_y, radius_x, radius_y, color):
        for y in range(int(center_y - radius_y) - 1, int(center_y + radius_y) + 2):
            for x in range(int(center_x - radius_x) - 1, int(center_x + radius_x) + 2):
                # El +0.5 evita los pixeles sueltos en los cuatro extremos del círculo.
                if ((x - center_x) / (radius_x + 0.5)) ** 2 + ((y - center_y) / (radius_y + 0.5)) ** 2 <= 1:
                    self.set_pixel(x, y, color)

    def fill_circle(self, center_x, center_y, radius, color):
        self.fill_ellipse(center_x, center_y, radius, radius, color)

    def draw_line(self, x0, y0, x1, y1, color):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for step in range(int(steps) + 1):
            progress = step / steps
            self.set_pixel(round(x0 + (x1 - x0) * progress), round(y0 + (y1 - y0) * progress), color)

    def fill_polygon(self, points, color):
        points = list(points)
        heights = [point[1] for point in points]
        for y in range(int(min(heights)), int(max(heights)) + 1):
            crossings = sorted(_edge_crossings(points, y + 0.5))
            for start, end in zip(crossings[::2], crossings[1::2]):
                for x in range(round(start), round(end)):
                    self.set_pixel(x, y, color)

    def fill_polygon_outlined(self, points, color, outline_color):
        points = list(points)
        for offset_x, offset_y in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            self.fill_polygon([(x + offset_x, y + offset_y) for x, y in points], outline_color)
        self.fill_polygon(points, color)

    def stamp_bitmap(self, bitmap, x, y, color, scale=1):
        """bitmap es una lista de strings donde '#' es un pixel pintado."""
        for row_index, row in enumerate(bitmap):
            for column_index, cell in enumerate(row):
                if cell == "#":
                    self.fill_rect(x + column_index * scale, y + row_index * scale, scale, scale, color)


def star_points(center_x, center_y, outer_radius, inner_radius, tips, rotation=-math.pi / 2):
    points = []
    for index in range(tips * 2):
        radius = outer_radius if index % 2 == 0 else inner_radius
        angle = rotation + index * math.pi / tips
        points.append((center_x + radius * math.cos(angle), center_y + radius * math.sin(angle)))
    return points


def save_as_png(canvas, path, scale, scanline_strength=0.2):
    """Escala cada pixel a scale×scale y oscurece sus últimas subfilas para simular un monitor CRT."""
    scanline_rows = max(1, scale // 4)
    rows = []
    for pixel_row in canvas.pixels:
        bright_line = b"".join(bytes(color) * scale for color in pixel_row)
        dim_line = bytes(int(value * (1 - scanline_strength)) for value in bright_line)
        for sub_row in range(scale):
            is_scanline = sub_row >= scale - scanline_rows
            rows.append(b"\x00" + (dim_line if is_scanline else bright_line))
    header = struct.pack(">IIBBBBB", canvas.width * scale, canvas.height * scale, 8, 2, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", header)
        + _png_chunk(b"IDAT", zlib.compress(b"".join(rows), 9))
        + _png_chunk(b"IEND", b"")
    )
    path.write_bytes(png)


def _is_outside_corner(column, row, width, height, radius):
    distance_x = max(radius - column, 0, column - (width - 1 - radius))
    distance_y = max(radius - row, 0, row - (height - 1 - radius))
    return distance_x**2 + distance_y**2 > radius**2


def _edge_crossings(points, scan_y):
    crossings = []
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
        if (y0 <= scan_y < y1) or (y1 <= scan_y < y0):
            crossings.append(x0 + (scan_y - y0) * (x1 - x0) / (y1 - y0))
    return crossings


def _png_chunk(kind, data):
    checksum = zlib.crc32(kind + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", checksum)
