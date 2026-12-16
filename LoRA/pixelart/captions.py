"""Textos descriptivos (captions) para cada carta, armados con los mismos datos con que se dibujó."""

TRIGGER_WORD = "blt_style"
STYLE_SUFFIX = "crt scanlines"

BACKGROUND_PHRASES = {
    "red-blue": "red and blue",
    "green-felt": "green felt and gold",
    "purple-orange": "purple and orange",
    "teal-magenta": "teal and magenta",
    "midnight-gold": "midnight blue and gold",
    "lime-violet": "lime green and violet",
}
MATERIAL_PHRASES = {
    "plain": "plain cream card",
    "gold": "shiny gold card",
    "steel": "brushed steel card",
    "glass": "translucent glass card",
    "stone": "speckled stone card",
    "holographic": "holographic card",
    "polychrome": "polychrome rainbow card",
    "foil": "shiny blue foil card",
}
ARCANA_WITHOUT_ARTICLE = {"strength", "justice", "death", "temperance", "judgement"}
EYE_PHRASES = {
    "dots": "dot eyes",
    "sunglasses": "black sunglasses",
    "x": "x eyes",
    "stars": "gold star eyes",
    "monocle": "gold monocle",
}
MOUTH_PHRASES = {"smile": "smiling", "grin": "toothy grin", "open": "open mouth", "smirk": "smirk"}
EXTRA_PHRASES = {"none": None, "red-nose": "red clown nose", "blush": "pink blush", "diamond-tattoo": "blue diamond tattoo"}


def poker_caption(rank_name, suit, material, seal, background):
    seal_phrase = None if seal == "no" else f"{seal} wax seal"
    return _join(
        "pixel art playing card", f"{rank_name} of {suit}", MATERIAL_PHRASES[material], seal_phrase,
        _background_phrase(background),
    )


def tarot_caption(slug, number_in_roman, palette_name, background):
    arcana_name = slug.replace("-", " ")
    if slug not in ARCANA_WITHOUT_ARTICLE:
        arcana_name = f"the {arcana_name}"
    return _join(
        "pixel art tarot card", arcana_name, f"major arcana {number_in_roman}",
        f"{palette_name.replace('-', ' and ')} palette", _background_phrase(background),
    )


def joker_caption(joker, background):
    prong_word = {2: "two", 3: "three"}[joker.prongs]
    return _join(
        "pixel art joker card", f"jester with {joker.hat.replace('-', ' and ')} {prong_word}-pointed hat with bells",
        f"{joker.face} face", EYE_PHRASES[joker.eyes], MOUTH_PHRASES[joker.mouth], EXTRA_PHRASES[joker.extra],
        f"{joker.card} card", _background_phrase(background),
    )


def _background_phrase(background):
    return f"swirling {BACKGROUND_PHRASES[background]} psychedelic background"


def _join(*phrases):
    return ", ".join([TRIGGER_WORD, *(phrase for phrase in phrases if phrase), STYLE_SUFFIX])
