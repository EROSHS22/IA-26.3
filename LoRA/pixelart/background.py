"""Fondos psicodélicos de pintura derretida en remolino, posterizados a pocas bandas de color."""
import math

from .colors import darken

BACKGROUND_PALETTES = {
    "red-blue": [(28, 22, 48), (58, 72, 140), (170, 40, 52), (222, 72, 70)],
    "green-felt": [(14, 40, 32), (28, 84, 60), (48, 130, 90), (200, 170, 70)],
    "purple-orange": [(30, 16, 48), (92, 40, 120), (200, 90, 40), (240, 160, 60)],
    "teal-magenta": [(14, 36, 48), (28, 110, 120), (170, 40, 120), (230, 110, 170)],
    "midnight-gold": [(10, 12, 30), (30, 40, 90), (70, 80, 150), (220, 180, 80)],
    "lime-violet": [(24, 20, 40), (80, 40, 130), (110, 180, 60), (190, 230, 100)],
}


def paint_swirl_background(canvas, palette, rng):
    center_x = canvas.width / 2 + rng.uniform(-24, 24)
    center_y = canvas.height / 2 + rng.uniform(-24, 24)
    arms = rng.choice([1, 2, 3])
    twist = rng.uniform(0.05, 0.12)
    phase = rng.uniform(0, math.tau)
    farthest_distance = math.hypot(canvas.width, canvas.height) / 2
    for y in range(canvas.height):
        for x in range(canvas.width):
            distance = math.hypot(x - center_x, y - center_y)
            angle = math.atan2(y - center_y, x - center_x)
            wave = math.sin(angle * arms + distance * twist + phase) + 0.5 * math.sin(distance * 0.21 - angle * 2 + phase)
            band = min(max(int((wave + 1.5) / 3 * len(palette)), 0), len(palette) - 1)
            # La viñeta va en escalones para conservar el look posterizado del pixel art.
            vignette = round(0.45 * (distance / farthest_distance) ** 2 * 8) / 8
            canvas.pixels[y][x] = darken(palette[band], vignette)
