import colorsys


def mix(color_a, color_b, amount):
    return tuple(clamp_channel(a + (b - a) * amount) for a, b in zip(color_a, color_b))


def darken(color, amount):
    return mix(color, (0, 0, 0), amount)


def lighten(color, amount):
    return mix(color, (255, 255, 255), amount)


def from_hue(hue, saturation=0.7, value=0.95):
    red, green, blue = colorsys.hsv_to_rgb(hue % 1, saturation, value)
    return (clamp_channel(red * 255), clamp_channel(green * 255), clamp_channel(blue * 255))


def clamp_channel(value):
    return max(0, min(255, int(round(value))))
