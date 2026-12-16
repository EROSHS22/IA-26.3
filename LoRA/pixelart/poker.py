"""Cartas de póker con material (textura del cuerpo) y sello opcional."""
import math

from .card_shell import BORDER_COLOR, CARD_HEIGHT, CARD_WIDTH, card_origin, draw_card_shell
from .colors import darken, from_hue, lighten, mix
from .glyphs import SUIT_ICON_SIZE, SUIT_ICONS, draw_text, text_width

RANK_NAMES = {
    "A": "ace", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
    "8": "eight", "9": "nine", "10": "ten", "J": "jack", "Q": "queen", "K": "king",
}
SUITS = ["hearts", "diamonds", "spades", "clubs"]
MATERIALS = ["plain", "gold", "steel", "glass", "stone", "holographic", "polychrome", "foil"]
SEALS = ["no", "no", "red", "blue", "gold", "purple"]

CREAM = (240, 232, 214)
SUIT_INK = {"hearts": (196, 36, 52), "diamonds": (196, 36, 52), "spades": (30, 30, 46), "clubs": (30, 30, 46)}
SEAL_COLORS = {"red": (210, 50, 50), "blue": (60, 110, 220), "gold": (240, 190, 60), "purple": (150, 70, 200)}


def draw_poker_card(canvas, rng, rank, suit, material, seal):
    x, y = card_origin(canvas, rng)
    draw_card_shell(canvas, x, y, _material_painter(material, canvas, rng))
    ink = (70, 64, 58) if material == "stone" else SUIT_INK[suit]
    _draw_corner_indices(canvas, x, y, rank, SUIT_ICONS[suit], ink)
    big_icon_size = SUIT_ICON_SIZE * 3
    canvas.stamp_bitmap(SUIT_ICONS[suit], x + (CARD_WIDTH - big_icon_size) // 2, y + (CARD_HEIGHT - big_icon_size) // 2, ink, scale=3)
    if seal != "no":
        _draw_seal(canvas, x + CARD_WIDTH - 10, y + 10, SEAL_COLORS[seal])


def _draw_corner_indices(canvas, x, y, rank, suit_icon, ink):
    draw_text(canvas, rank, x + 4, y + 4, ink)
    canvas.stamp_bitmap(suit_icon, x + 4, y + 11, ink)
    draw_text(canvas, rank, x + CARD_WIDTH - 4 - text_width(rank), y + CARD_HEIGHT - 9, ink)
    canvas.stamp_bitmap(suit_icon, x + CARD_WIDTH - 4 - SUIT_ICON_SIZE, y + CARD_HEIGHT - 18, ink)


def _draw_seal(canvas, center_x, center_y, color):
    canvas.fill_circle(center_x, center_y, 5, BORDER_COLOR)
    canvas.fill_circle(center_x, center_y, 4, color)
    canvas.fill_circle(center_x, center_y, 2, lighten(color, 0.35))
    canvas.set_pixel(center_x - 2, center_y - 2, (255, 255, 255))


def _material_painter(material, canvas, rng):
    """Devuelve una función (x, y) -> color con la textura del material."""
    # El vidrio deja ver el fondo, así que se guarda antes de dibujar la sombra y el borde encima.
    background = [row[:] for row in canvas.pixels]
    painters = {
        "plain": lambda x, y: CREAM,
        "gold": lambda x, y: (255, 232, 130) if (x + y) % 14 < 2 else (226, 176, 52),
        "steel": lambda x, y: lighten((160, 170, 186), 0.15) if x % 3 == 0 else (160, 170, 186),
        "glass": lambda x, y: lighten(mix(background[y][x], (210, 240, 255), 0.45), 0.4 if (x + y) % 20 < 3 else 0),
        "stone": lambda x, y: _stone_speckle(rng),
        "holographic": lambda x, y: mix(CREAM, from_hue((x + y) / 40), 0.35),
        "polychrome": lambda x, y: from_hue((x * 0.8 + y * 1.3) / 60, 0.5, 0.95),
        "foil": lambda x, y: mix((170, 190, 230), (240, 246, 255), 0.5 + 0.5 * math.sin((x - y) / 3)),
    }
    return painters[material]


def _stone_speckle(rng):
    roll = rng.random()
    if roll < 0.12:
        return darken((132, 126, 120), 0.25)
    if roll < 0.18:
        return lighten((132, 126, 120), 0.2)
    return (132, 126, 120)
