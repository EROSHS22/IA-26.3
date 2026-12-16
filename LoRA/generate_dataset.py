"""Genera el dataset "casino retro en pixel art" para entrenar un LoRA de texto a imagen.

Tres familias de cartas sobre fondos psicodélicos con efecto CRT:
póker con materiales y sellos, arcanos mayores del tarot y jokers originales.
Escribe metadata.jsonl (formato imagefolder de Hugging Face) con el caption de cada imagen.

Uso: python3 generate_dataset.py [--output dataset] [--scale 8]
"""
import argparse
import itertools
import json
import random
from pathlib import Path

from pixelart.background import BACKGROUND_PALETTES, paint_swirl_background
from pixelart.captions import joker_caption, poker_caption, tarot_caption
from pixelart.canvas import PixelCanvas, save_as_png
from pixelart.jokers import draw_joker_card, random_unique_jokers
from pixelart.poker import MATERIALS, RANK_NAMES, SEALS, SUITS, draw_poker_card
from pixelart.tarot import TAROT_PALETTES, draw_tarot_card, to_roman
from pixelart.tarot_icons import MAJOR_ARCANA

CANVAS_SIZE = 128
POKER_CARD_COUNT = 120
JOKER_COUNT = 48


def main():
    arguments = parse_arguments()
    output_folder = Path(arguments.output)
    output_folder.mkdir(parents=True, exist_ok=True)
    metadata_lines = []
    for name, canvas, caption in itertools.chain(poker_images(), tarot_images(), joker_images()):
        save_as_png(canvas, output_folder / f"{name}.png", arguments.scale)
        metadata_lines.append(json.dumps({"file_name": f"{name}.png", "text": caption}, ensure_ascii=False))
    (output_folder / "metadata.jsonl").write_text("\n".join(metadata_lines) + "\n", encoding="utf-8")
    print(f"{len(metadata_lines)} imágenes de {CANVAS_SIZE * arguments.scale}px y metadata.jsonl en {output_folder}/")


def poker_images():
    for index in range(POKER_CARD_COUNT):
        rng = random.Random(f"poker-{index}")
        # Material y palo rotan en orden para que el dataset quede balanceado.
        material = MATERIALS[index % len(MATERIALS)]
        suit = SUITS[(index // len(MATERIALS)) % len(SUITS)]
        rank = rng.choice(list(RANK_NAMES))
        seal = rng.choice(SEALS)
        canvas, background = new_canvas_with_background(rng)
        draw_poker_card(canvas, rng, rank, suit, material, seal)
        caption = poker_caption(RANK_NAMES[rank], suit, material, seal, background)
        yield f"poker_{RANK_NAMES[rank]}-of-{suit}_{material}_{seal}-seal_bg-{background}_{index:03d}", canvas, caption


def tarot_images():
    for palette_name, palette in TAROT_PALETTES.items():
        for number, (slug, title, draw_icon) in enumerate(MAJOR_ARCANA):
            rng = random.Random(f"tarot-{palette_name}-{number}")
            canvas, background = new_canvas_with_background(rng)
            draw_tarot_card(canvas, rng, number, title, draw_icon, palette)
            caption = tarot_caption(slug, to_roman(number), palette_name, background)
            yield f"tarot_{number:02d}-{slug}_{palette_name}_bg-{background}", canvas, caption


def joker_images():
    jokers = random_unique_jokers(JOKER_COUNT, random.Random("jokers"))
    for index, joker in enumerate(jokers):
        rng = random.Random(f"joker-{index}")
        canvas, background = new_canvas_with_background(rng)
        draw_joker_card(canvas, rng, joker)
        traits = f"{joker.prongs}-prong-hat-{joker.hat}_{joker.face}-face_{joker.eyes}-eyes_{joker.mouth}_{joker.extra}"
        yield f"joker_{traits}_{joker.card}-card_bg-{background}_{index:03d}", canvas, joker_caption(joker, background)


def new_canvas_with_background(rng):
    background = rng.choice(list(BACKGROUND_PALETTES))
    canvas = PixelCanvas(CANVAS_SIZE, CANVAS_SIZE)
    paint_swirl_background(canvas, BACKGROUND_PALETTES[background], rng)
    return canvas, background


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", default="dataset", help="carpeta de salida")
    parser.add_argument("--scale", type=int, default=8, help="8 = 1024px (SDXL/Flux), 4 = 512px (SD 1.5)")
    return parser.parse_args()


if __name__ == "__main__":
    main()
