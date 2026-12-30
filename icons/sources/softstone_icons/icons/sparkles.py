"""One large star with four points, a plus and a dot."""
from softstone_icons.parts import *

LUCIDE = 'sparkles'
CATEGORY = 'things'
TAGS = 'ai, magic, new, clean'
STATUS = 'approved'


def draw():
    x, y = 11.3, 12.8
    shape = []
    for k in range(4):
        shape += turn([(x, y - 12.2, 1.6), (x + 3.2, y - 3.2, 2.2)], 90 * k, x, y)
    white = grow(shape, -LINE)
    for k in (6, 4, 2, 0):
        shape = blunt(shape, k, 2.4, 1.2)
    return Icon(body(shape, white=white), plus_mark(19.8, 4.2, 2.8), dot(3.6, 20.4, 1.7))
