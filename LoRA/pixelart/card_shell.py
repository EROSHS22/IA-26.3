"""Forma común de todas las cartas: sombra, borde redondeado y cuerpo."""
from .colors import darken

CARD_WIDTH = 60
CARD_HEIGHT = 88
BORDER_COLOR = (34, 28, 44)


def card_origin(canvas, rng):
    """Esquina superior izquierda: centrada, con un pequeño desplazamiento para que no todas sean idénticas."""
    x = (canvas.width - CARD_WIDTH) // 2 + rng.randint(-6, 6)
    y = (canvas.height - CARD_HEIGHT) // 2 + rng.randint(-4, 4)
    return x, y


def draw_card_shell(canvas, x, y, body_paint):
    canvas.fill_rounded_rect(x + 3, y + 4, CARD_WIDTH, CARD_HEIGHT, lambda px, py: darken(canvas.get_pixel(px, py), 0.55), radius=3)
    canvas.fill_rounded_rect(x, y, CARD_WIDTH, CARD_HEIGHT, BORDER_COLOR, radius=3)
    canvas.fill_rounded_rect(x + 1, y + 1, CARD_WIDTH - 2, CARD_HEIGHT - 2, body_paint, radius=2)
