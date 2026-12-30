"""The large star of sparkles, alone in the middle."""
from softstone_icons.parts import *

LUCIDE = 'sparkle'
CATEGORY = 'things'
TAGS = 'ai, magic, new, star, shine'
STATUS = 'approved'


def draw():
    shape = []
    for k in range(4):
        shape += turn([(12, -1.3, 1.8), (15.6, 8.4, 2.4)], 90 * k)
    white = grow(shape, -LINE)
    for k in (6, 4, 2, 0):
        white = blunt(white, k, .7, .5)
        shape = blunt(shape, k, 2.6, 1.3)
    return Icon(body(shape, white=white))
