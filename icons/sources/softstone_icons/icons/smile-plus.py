"""A face with a plus, which stands where the ring opens. One bend opens it."""
from softstone_icons.parts import *

LUCIDE = 'smile-plus'
CATEGORY = 'people'
TAGS = 'emoji, reaction, add, face'
STATUS = 'approved'


def draw():
    x, y, r, gap = 19.5, 4.4, 3.3, 1.7
    return Icon(
        circle(),
        dot(8.7, 11.2, 1.25),
        dot(14.5, 11.2, 1.25),
        line((7, 14.7), (11.7, 19, 5.8), (16.4, 14.7)),
        clear(box(x - r - gap, -3, 27, y + r + gap, 0, 0, 0, 5)),
        [line(*p.points, ink=True) for p in plus_mark(x, y, r)],
    )
