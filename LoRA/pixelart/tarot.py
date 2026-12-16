"""Cartas de arcanos mayores: numeral romano arriba, ícono en un círculo y nombre abajo."""
from collections import namedtuple

from .card_shell import CARD_WIDTH, card_origin, draw_card_shell
from .glyphs import draw_centered_text

TarotPalette = namedtuple("TarotPalette", "body accent window ink")

TAROT_PALETTES = {
    "violet-gold": TarotPalette(body=(52, 30, 86), accent=(232, 186, 72), window=(92, 60, 140), ink=(250, 230, 170)),
    "teal-cream": TarotPalette(body=(20, 70, 80), accent=(240, 226, 190), window=(36, 110, 120), ink=(255, 200, 120)),
    "crimson-gold": TarotPalette(body=(110, 24, 40), accent=(240, 190, 80), window=(160, 46, 60), ink=(255, 226, 160)),
}

TEXT_MARGIN = 4
ICON_WINDOW_RADIUS = 18


def draw_tarot_card(canvas, rng, number, title, draw_icon, palette):
    x, y = card_origin(canvas, rng)
    center_x = x + CARD_WIDTH // 2
    draw_card_shell(canvas, x, y, palette.body)
    canvas.draw_rect_outline(x + 3, y + 3, CARD_WIDTH - 6, 82, palette.accent)
    draw_centered_text(canvas, to_roman(number), center_x, y + 7, palette.accent, CARD_WIDTH - 2 * TEXT_MARGIN)
    icon_center_y = y + 40
    canvas.fill_circle(center_x, icon_center_y, ICON_WINDOW_RADIUS, palette.accent)
    canvas.fill_circle(center_x, icon_center_y, ICON_WINDOW_RADIUS - 1, palette.window)
    draw_icon(canvas, center_x, icon_center_y, palette)
    draw_centered_text(canvas, title, center_x, y + 67, palette.accent, CARD_WIDTH - 2 * TEXT_MARGIN)


def to_roman(number):
    if number == 0:
        return "0"
    numerals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    result = ""
    for value, symbol in numerals:
        while number >= value:
            result += symbol
            number -= value
    return result
