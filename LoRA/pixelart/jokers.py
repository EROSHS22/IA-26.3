"""Jokers originales: cara de bufón con gorro de puntas, ojos, boca y un detalle extra combinables."""
from dataclasses import dataclass

from .canvas import star_points
from .card_shell import BORDER_COLOR, CARD_HEIGHT, CARD_WIDTH, card_origin, draw_card_shell
from .colors import darken

CARD_COLORS = {
    "cream": (240, 232, 214), "sky": (150, 200, 240), "mint": (150, 220, 180),
    "peach": (245, 190, 150), "lilac": (200, 170, 230),
}
FACE_COLORS = {"white": (245, 240, 230), "yellow": (250, 226, 150), "green": (140, 200, 110), "blue": (130, 170, 230)}
HAT_COLORS = {
    "red-yellow": ((210, 50, 60), (250, 200, 60)),
    "purple-green": ((120, 60, 170), (80, 180, 90)),
    "blue-orange": ((50, 90, 200), (240, 140, 40)),
    "black-white": ((40, 40, 50), (235, 235, 235)),
}
EYE_STYLES = ["dots", "sunglasses", "x", "stars", "monocle"]
MOUTH_STYLES = ["smile", "grin", "open", "smirk"]
EXTRAS = ["none", "red-nose", "blush", "diamond-tattoo"]
PRONG_COUNTS = [2, 3]

GOLD = (250, 210, 70)
WHITE = (255, 255, 255)


@dataclass(frozen=True)
class Joker:
    prongs: int
    hat: str
    face: str
    eyes: str
    mouth: str
    extra: str
    card: str


def random_unique_jokers(count, rng):
    jokers = set()
    while len(jokers) < count:
        jokers.add(Joker(
            prongs=rng.choice(PRONG_COUNTS), hat=rng.choice(list(HAT_COLORS)), face=rng.choice(list(FACE_COLORS)),
            eyes=rng.choice(EYE_STYLES), mouth=rng.choice(MOUTH_STYLES), extra=rng.choice(EXTRAS),
            card=rng.choice(list(CARD_COLORS)),
        ))
    return sorted(jokers, key=lambda joker: str(joker))


def draw_joker_card(canvas, rng, joker):
    x, y = card_origin(canvas, rng)
    card_color = CARD_COLORS[joker.card]
    face_color = FACE_COLORS[joker.face]
    draw_card_shell(canvas, x, y, card_color)
    canvas.draw_rect_outline(x + 3, y + 3, CARD_WIDTH - 6, CARD_HEIGHT - 6, darken(card_color, 0.3))
    center_x, center_y = x + CARD_WIDTH // 2, y + 50
    _draw_hat(canvas, center_x, center_y, joker.prongs, HAT_COLORS[joker.hat])
    _draw_collar(canvas, center_x, center_y + 12, HAT_COLORS[joker.hat])
    canvas.fill_circle(center_x, center_y, 13, BORDER_COLOR)
    canvas.fill_circle(center_x, center_y, 12, face_color)
    EYE_PAINTERS[joker.eyes](canvas, center_x, center_y - 3, face_color)
    MOUTH_PAINTERS[joker.mouth](canvas, center_x, center_y)
    EXTRA_PAINTERS[joker.extra](canvas, center_x, center_y)


def _draw_hat(canvas, center_x, center_y, prongs, colors):
    base_y = center_y - 8
    tip_offsets = {2: [(-18, -30), (18, -30)], 3: [(-19, -28), (0, -35), (19, -28)]}[prongs]
    segment_width = 28 / prongs
    for index, (tip_x, tip_y) in enumerate(tip_offsets):
        left = center_x - 14 + index * segment_width
        prong = [(left, base_y), (left + segment_width, base_y), (center_x + tip_x, center_y + tip_y)]
        canvas.fill_polygon_outlined(prong, colors[index % 2], BORDER_COLOR)
    for tip_x, tip_y in tip_offsets:
        canvas.fill_circle(center_x + tip_x, center_y + tip_y, 3.5, BORDER_COLOR)
        canvas.fill_circle(center_x + tip_x, center_y + tip_y, 2.5, GOLD)


def _draw_collar(canvas, center_x, top_y, colors):
    for index in range(5):
        left = center_x - 15 + index * 6
        canvas.fill_polygon_outlined([(left, top_y), (left + 6, top_y), (left + 3, top_y + 7)], colors[index % 2], BORDER_COLOR)


def _dot_eyes(canvas, center_x, eye_y, face_color):
    for eye_x in (center_x - 5, center_x + 4):
        canvas.fill_rect(eye_x, eye_y - 1, 2, 3, BORDER_COLOR)


def _sunglasses(canvas, center_x, eye_y, face_color):
    canvas.fill_rect(center_x - 10, eye_y - 2, 8, 4, BORDER_COLOR)
    canvas.fill_rect(center_x + 2, eye_y - 2, 8, 4, BORDER_COLOR)
    canvas.fill_rect(center_x - 2, eye_y - 2, 4, 1, BORDER_COLOR)
    canvas.set_pixel(center_x - 8, eye_y - 1, WHITE)
    canvas.set_pixel(center_x + 4, eye_y - 1, WHITE)


def _x_eyes(canvas, center_x, eye_y, face_color):
    for eye_x in (center_x - 5, center_x + 5):
        canvas.draw_line(eye_x - 2, eye_y - 2, eye_x + 2, eye_y + 2, BORDER_COLOR)
        canvas.draw_line(eye_x - 2, eye_y + 2, eye_x + 2, eye_y - 2, BORDER_COLOR)


def _star_eyes(canvas, center_x, eye_y, face_color):
    for eye_x in (center_x - 5, center_x + 5):
        canvas.fill_polygon_outlined(star_points(eye_x, eye_y, 4, 1.6, 5), GOLD, BORDER_COLOR)


def _monocle(canvas, center_x, eye_y, face_color):
    canvas.fill_rect(center_x - 5, eye_y - 1, 2, 3, BORDER_COLOR)
    canvas.fill_circle(center_x + 5, eye_y, 4, GOLD)
    canvas.fill_circle(center_x + 5, eye_y, 3, face_color)
    canvas.fill_rect(center_x + 4, eye_y - 1, 2, 3, BORDER_COLOR)
    canvas.draw_line(center_x + 8, eye_y + 3, center_x + 10, eye_y + 11, GOLD)


def _smile(canvas, center_x, center_y):
    for offset in range(-6, 7):
        canvas.fill_rect(center_x + offset, center_y + 4 + (36 - offset * offset) // 12, 1, 2, BORDER_COLOR)


def _grin(canvas, center_x, center_y):
    canvas.fill_polygon([(center_x - 7, center_y + 3), (center_x + 8, center_y + 3), (center_x + 5, center_y + 9), (center_x - 4, center_y + 9)], BORDER_COLOR)
    canvas.fill_rect(center_x - 5, center_y + 4, 11, 2, WHITE)


def _open_mouth(canvas, center_x, center_y):
    canvas.fill_ellipse(center_x, center_y + 6, 3, 3.5, BORDER_COLOR)
    canvas.fill_rect(center_x - 1, center_y + 7, 3, 2, (200, 60, 70))


def _smirk(canvas, center_x, center_y):
    for offset in (0, 1):
        canvas.draw_line(center_x - 4, center_y + 6 + offset, center_x + 5, center_y + 4 + offset, BORDER_COLOR)
    canvas.set_pixel(center_x + 6, center_y + 3, BORDER_COLOR)


def _no_extra(canvas, center_x, center_y):
    pass


def _red_nose(canvas, center_x, center_y):
    canvas.fill_circle(center_x, center_y + 1, 2.5, (220, 40, 50))
    canvas.set_pixel(center_x - 1, center_y, WHITE)


def _blush(canvas, center_x, center_y):
    canvas.fill_rect(center_x - 10, center_y + 2, 3, 2, (240, 130, 150))
    canvas.fill_rect(center_x + 8, center_y + 2, 3, 2, (240, 130, 150))


def _diamond_tattoo(canvas, center_x, center_y):
    canvas.fill_polygon([(center_x - 6, center_y + 1), (center_x - 3, center_y + 4), (center_x - 6, center_y + 7), (center_x - 9, center_y + 4)], (60, 110, 220))


EYE_PAINTERS = {"dots": _dot_eyes, "sunglasses": _sunglasses, "x": _x_eyes, "stars": _star_eyes, "monocle": _monocle}
MOUTH_PAINTERS = {"smile": _smile, "grin": _grin, "open": _open_mouth, "smirk": _smirk}
EXTRA_PAINTERS = {"none": _no_extra, "red-nose": _red_nose, "blush": _blush, "diamond-tattoo": _diamond_tattoo}
