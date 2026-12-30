"""One piece, standing straight: a knob above, a knob at the right and a notch at the left, all with necks."""
from softstone_icons.parts import *

LUCIDE = 'puzzle'
CATEGORY = 'code'
TAGS = 'piece, plugin, extension, addon, integration'
STATUS = 'approved'


def draw():
    l, t, r, b = 1.5, 6, 18, 22.5
    x, y = (l + r) / 2, (t + b) / 2
    knob = [(-2.8, 0, .9), (-4.3, -2.1, 1.1), (-4, -5, (1.8, 2.4)), (4, -5, (2.4, 1.8)), (4.3, -2.1, 1.1), (2.8, 0, .9)]
    white = [(-.85, 2, .7), (-.85, .5, .8), (-2.3, -1.5, .7), (-2.1, -3, .7),
             (2.1, -3, .7), (2.3, -1.5, .7), (.85, .5, .8), (.85, 2, .7)]
    notch = [(-1.9, 0, .8), (-3.1, -1.6, 1), (-2.9, -4.2, (1.6, 2.2)),
             (2.9, -4.2, (2.2, 1.6)), (3.1, -1.6, 1), (1.9, 0, .8)]
    shape = [
        (l, t, 2.6), *[(x + u, t + v, c) for u, v, c in knob], (r, t, 2.6), *[(r - v, y + u, c) for u, v, c in knob],
        (r, b, 4), (l, b, 2.6), *[(l - v, y - u, c) for u, v, c in notch],
    ]
    inside = [
        (l + 2, t + 2, .7), *[(x + u, t + v, c) for u, v, c in white],
        (r - 2, t + 2, .7), *[(r - v, y + u, c) for u, v, c in white], (r - 2, b - 2, 2.2), (l + 2, b - 2, .7),
        (l + 2, y + 4.4, .8), (l + 6.2, y + 4.8, 2.6), (l + 6.2, y - 4.8, 2.6), (l + 2, y - 4.4, .8),
    ]
    return Icon(body(shape, white=inside))
