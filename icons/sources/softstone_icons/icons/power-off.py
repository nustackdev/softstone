"""Off: power struck through, on a true ring, with white on both sides of the slash."""
from softstone_icons.parts import *

LUCIDE = 'power-off'
CATEGORY = 'code'
TAGS = 'shut down, off, disabled, no power'
STATUS = 'approved'
CURVE = 'cut in two, a ring of ours is a corner of a tile'


def draw():
    return Icon(
        line(*wheel(12, 12.8, 9.2), closed=True, heavy=2.4), clear([(12, 12), (19.6, 1), (4.4, 1)]),
        line((12, 1.4), (12, 7), heavy=2.4),
        clear([(-2.1, 2.1), (2.1, -2.1), (26.1, 21.9), (21.9, 26.1)]),
        line((2.6, 2.6), (21.4, 21.4), heavy=2.4), sign=True,
    )
