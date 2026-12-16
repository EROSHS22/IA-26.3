"""Un ícono simple por arcano mayor, dibujado dentro de un círculo de radio ~16 centrado en (cx, cy).

Cada función recibe la paleta del tarot: ink (trazo principal), accent (detalles) y window (fondo del círculo).
"""
import math

from .canvas import star_points
from .glyphs import SUIT_ICONS


def fool(canvas, cx, cy, palette):
    canvas.draw_line(cx - 9, cy + 10, cx + 7, cy - 8, palette.ink)
    canvas.draw_line(cx - 8, cy + 10, cx + 8, cy - 8, palette.ink)
    canvas.fill_circle(cx + 8, cy - 9, 4, palette.accent)
    canvas.fill_circle(cx - 6, cy - 6, 2, palette.ink)


def magician(canvas, cx, cy, palette):
    for ring_x in (cx - 4, cx + 4):
        canvas.fill_circle(ring_x, cy - 8, 4, palette.ink)
        canvas.fill_circle(ring_x, cy - 8, 2, palette.window)
    canvas.fill_rect(cx - 1, cy - 2, 3, 14, palette.ink)
    canvas.fill_rect(cx - 1, cy - 2, 3, 2, palette.accent)


def high_priestess(canvas, cx, cy, palette):
    canvas.fill_rect(cx - 11, cy - 10, 4, 21, palette.ink)
    canvas.fill_rect(cx + 8, cy - 10, 4, 21, palette.ink)
    canvas.fill_circle(cx, cy, 6, palette.accent)
    canvas.fill_circle(cx + 3, cy - 2, 5, palette.window)


def empress(canvas, cx, cy, palette):
    canvas.fill_circle(cx, cy - 4, 7, palette.ink)
    canvas.fill_circle(cx, cy - 4, 4, palette.window)
    canvas.fill_rect(cx - 1, cy + 3, 3, 10, palette.ink)
    canvas.fill_rect(cx - 4, cy + 7, 9, 3, palette.ink)


def emperor(canvas, cx, cy, palette):
    crown = [(cx - 10, cy + 6), (cx - 10, cy - 6), (cx - 5, cy), (cx, cy - 9), (cx + 5, cy), (cx + 10, cy - 6), (cx + 11, cy + 6)]
    canvas.fill_polygon(crown, palette.accent)
    canvas.fill_rect(cx - 10, cy + 3, 21, 4, palette.ink)
    for jewel_x, jewel_y in ((cx - 10, cy - 7), (cx, cy - 10), (cx + 10, cy - 7)):
        canvas.fill_circle(jewel_x, jewel_y, 1.5, palette.ink)


def hierophant(canvas, cx, cy, palette):
    canvas.fill_rect(cx - 1, cy - 11, 3, 23, palette.accent)
    for bar_y, half_width in ((cy - 7, 4), (cy - 3, 6), (cy + 1, 8)):
        canvas.fill_rect(cx - half_width, bar_y, half_width * 2 + 1, 2, palette.accent)


def lovers(canvas, cx, cy, palette):
    canvas.stamp_bitmap(SUIT_ICONS["hearts"], cx - 12, cy - 8, palette.ink, scale=2)
    canvas.stamp_bitmap(SUIT_ICONS["hearts"], cx - 2, cy - 5, palette.accent, scale=2)


def chariot(canvas, cx, cy, palette):
    canvas.fill_polygon([(cx - 11, cy - 6), (cx, cy - 12), (cx + 11, cy - 6)], palette.accent)
    canvas.fill_rect(cx - 9, cy - 6, 19, 10, palette.ink)
    for wheel_x in (cx - 6, cx + 6):
        canvas.fill_circle(wheel_x, cy + 6, 4, palette.accent)
        canvas.fill_circle(wheel_x, cy + 6, 2, palette.window)


def strength(canvas, cx, cy, palette):
    canvas.fill_polygon(star_points(cx, cy, 14, 9, 12), palette.accent)
    canvas.fill_circle(cx, cy, 8, palette.ink)
    canvas.fill_rect(cx - 4, cy - 2, 2, 2, palette.window)
    canvas.fill_rect(cx + 3, cy - 2, 2, 2, palette.window)
    canvas.fill_rect(cx - 1, cy + 2, 3, 2, palette.accent)


def hermit(canvas, cx, cy, palette):
    canvas.draw_line(cx, cy - 13, cx, cy - 8, palette.ink)
    canvas.fill_polygon([(cx - 6, cy - 4), (cx, cy - 9), (cx + 7, cy - 4)], palette.ink)
    canvas.fill_rect(cx - 5, cy - 4, 11, 13, palette.ink)
    canvas.fill_rect(cx - 3, cy - 2, 7, 9, palette.accent)
    canvas.fill_polygon(star_points(cx + 0.5, cy + 2.5, 3, 1.3, 6), palette.ink)
    canvas.fill_rect(cx - 6, cy + 9, 13, 2, palette.ink)


def wheel_of_fortune(canvas, cx, cy, palette):
    canvas.fill_circle(cx, cy, 12, palette.ink)
    canvas.fill_circle(cx, cy, 10, palette.window)
    for spoke in range(8):
        angle = spoke * math.pi / 4
        canvas.draw_line(cx, cy, round(cx + 10 * math.cos(angle)), round(cy + 10 * math.sin(angle)), palette.ink)
    canvas.fill_circle(cx, cy, 3, palette.accent)


def justice(canvas, cx, cy, palette):
    canvas.fill_rect(cx - 1, cy - 10, 3, 22, palette.ink)
    canvas.fill_rect(cx - 11, cy - 8, 23, 2, palette.ink)
    for side in (-1, 1):
        hook_x = cx + side * 10
        canvas.draw_line(hook_x, cy - 6, hook_x - 3, cy + 2, palette.ink)
        canvas.draw_line(hook_x, cy - 6, hook_x + 3, cy + 2, palette.ink)
        canvas.fill_polygon([(hook_x - 4, cy + 2), (hook_x + 5, cy + 2), (hook_x + 3, cy + 5), (hook_x - 2, cy + 5)], palette.accent)
    canvas.fill_rect(cx - 5, cy + 11, 11, 2, palette.ink)


def hanged_man(canvas, cx, cy, palette):
    canvas.fill_rect(cx - 11, cy - 12, 23, 2, palette.ink)
    canvas.fill_rect(cx - 11, cy - 12, 2, 24, palette.ink)
    canvas.draw_line(cx, cy - 10, cx, cy - 7, palette.ink)
    canvas.fill_rect(cx - 1, cy - 7, 3, 10, palette.accent)
    canvas.fill_rect(cx - 5, cy + 1, 11, 2, palette.accent)
    canvas.fill_circle(cx, cy + 7, 3, palette.accent)


def death(canvas, cx, cy, palette):
    canvas.fill_circle(cx, cy - 3, 10, palette.ink)
    canvas.fill_rect(cx - 5, cy + 5, 11, 5, palette.ink)
    canvas.fill_circle(cx - 4, cy - 3, 2.5, palette.window)
    canvas.fill_circle(cx + 4, cy - 3, 2.5, palette.window)
    canvas.fill_polygon([(cx, cy + 1), (cx - 2, cy + 4), (cx + 2, cy + 4)], palette.window)
    for tooth_x in range(cx - 4, cx + 5, 2):
        canvas.fill_rect(tooth_x, cy + 6, 1, 3, palette.window)


def temperance(canvas, cx, cy, palette):
    canvas.fill_polygon([(cx - 13, cy - 2), (cx - 5, cy - 2), (cx - 7, cy + 9), (cx - 11, cy + 9)], palette.ink)
    canvas.fill_polygon([(cx + 5, cy + 1), (cx + 13, cy + 1), (cx + 11, cy + 11), (cx + 7, cy + 11)], palette.ink)
    for step in range(19):
        arc_x = cx - 9 + step
        arc_y = cy - 3 - round(9 * math.sin(math.pi * step / 18)) + step // 6
        canvas.fill_rect(arc_x, arc_y, 1, 2, palette.accent)


def devil(canvas, cx, cy, palette):
    canvas.fill_polygon([(cx - 8, cy - 4), (cx - 12, cy - 14), (cx - 3, cy - 8)], palette.accent)
    canvas.fill_polygon([(cx + 8, cy - 4), (cx + 12, cy - 14), (cx + 3, cy - 8)], palette.accent)
    canvas.fill_circle(cx, cy, 9, palette.ink)
    canvas.fill_polygon([(cx - 6, cy - 3), (cx - 2, cy - 1), (cx - 6, cy)], palette.window)
    canvas.fill_polygon([(cx + 6, cy - 3), (cx + 2, cy - 1), (cx + 6, cy)], palette.window)
    canvas.fill_rect(cx - 4, cy + 4, 9, 1, palette.window)
    canvas.set_pixel(cx - 5, cy + 3, palette.window)
    canvas.set_pixel(cx + 5, cy + 3, palette.window)


def tower(canvas, cx, cy, palette):
    canvas.fill_rect(cx - 6, cy - 6, 13, 18, palette.ink)
    for crenel_x in (cx - 6, cx - 1, cx + 4):
        canvas.fill_rect(crenel_x, cy - 9, 3, 3, palette.ink)
    canvas.fill_rect(cx - 1, cy - 2, 3, 3, palette.accent)
    canvas.fill_rect(cx - 1, cy + 7, 3, 5, palette.window)
    bolt = [(cx + 9, cy - 11), (cx + 12, cy - 11), (cx + 11, cy - 6), (cx + 14, cy - 6), (cx + 7, cy + 3), (cx + 9, cy - 3), (cx + 7, cy - 3)]
    canvas.fill_polygon(bolt, palette.accent)


def star(canvas, cx, cy, palette):
    canvas.fill_polygon(star_points(cx, cy, 12, 5, 8), palette.ink)
    for small_x, small_y in ((cx - 11, cy - 10), (cx + 11, cy - 9), (cx - 10, cy + 11)):
        canvas.fill_polygon(star_points(small_x, small_y, 3, 1, 4), palette.accent)


def moon(canvas, cx, cy, palette):
    canvas.fill_circle(cx, cy, 11, palette.ink)
    canvas.fill_circle(cx + 5, cy - 3, 10, palette.window)
    for small_x, small_y in ((cx + 9, cy + 8), (cx + 4, cy + 11)):
        canvas.fill_polygon(star_points(small_x, small_y, 2.5, 1, 4), palette.accent)


def sun(canvas, cx, cy, palette):
    for ray in range(12):
        angle = ray * math.pi / 6
        for width_offset in (0, 0.5):
            start = (cx + (9 + width_offset) * math.cos(angle), cy + 9 * math.sin(angle))
            end = (cx + 14 * math.cos(angle + width_offset * 0.1), cy + 14 * math.sin(angle + width_offset * 0.1))
            canvas.draw_line(round(start[0]), round(start[1]), round(end[0]), round(end[1]), palette.accent)
    canvas.fill_circle(cx, cy, 8, palette.ink)
    canvas.fill_circle(cx, cy, 3, palette.accent)


def judgement(canvas, cx, cy, palette):
    for offset in (0, 1):
        canvas.draw_line(cx - 10 + offset, cy + 10, cx + 3 + offset, cy - 3, palette.ink)
    canvas.fill_polygon([(cx + 1, cy - 5), (cx + 10, cy - 13), (cx + 14, cy - 9), (cx + 6, cy - 1)], palette.accent)
    for ray_end in ((cx + 14, cy - 15), (cx + 16, cy - 11), (cx + 13, cy - 17)):
        canvas.draw_line(cx + 12, cy - 11, ray_end[0] + 2, ray_end[1] - 2, palette.ink)


def world(canvas, cx, cy, palette):
    canvas.fill_ellipse(cx, cy, 9, 13, palette.accent)
    canvas.fill_ellipse(cx, cy, 6, 10, palette.window)
    canvas.fill_polygon(star_points(cx, cy, 5, 2, 5), palette.ink)
    canvas.fill_rect(cx - 2, cy - 14, 5, 2, palette.ink)
    canvas.fill_rect(cx - 2, cy + 13, 5, 2, palette.ink)


MAJOR_ARCANA = [
    ("fool", "FOOL", fool),
    ("magician", "MAGICIAN", magician),
    ("high-priestess", "HIGH PRIESTESS", high_priestess),
    ("empress", "EMPRESS", empress),
    ("emperor", "EMPEROR", emperor),
    ("hierophant", "HIEROPHANT", hierophant),
    ("lovers", "LOVERS", lovers),
    ("chariot", "CHARIOT", chariot),
    ("strength", "STRENGTH", strength),
    ("hermit", "HERMIT", hermit),
    ("wheel-of-fortune", "WHEEL OF FORTUNE", wheel_of_fortune),
    ("justice", "JUSTICE", justice),
    ("hanged-man", "HANGED MAN", hanged_man),
    ("death", "DEATH", death),
    ("temperance", "TEMPERANCE", temperance),
    ("devil", "DEVIL", devil),
    ("tower", "TOWER", tower),
    ("star", "STAR", star),
    ("moon", "MOON", moon),
    ("sun", "SUN", sun),
    ("judgement", "JUDGEMENT", judgement),
    ("world", "WORLD", world),
]
