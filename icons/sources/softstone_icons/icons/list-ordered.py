"""Three rows, and the 1 and the 2 of softstone display in the middle of theirs. Filled they are 2.2."""
from softstone_icons.parts import *

LUCIDE = 'list-ordered'
CATEGORY = 'signs'
TAGS = 'numbered, steps, ranking, sequence'
STATUS = 'approved'


def draw():
    one = [line((5.2, 1.2), (5.2, 8.8)), line((2, 3.8), (5.1, 2.2))]
    two = [line((1.9, 15.9), (6.8, 15.9, 2.2), (6.8, 18.1, 1), (.4, 23.6)), line((2.1, 21.8), (7.8, 21.8))]
    flat = clear(box(-3, 22.8, 9, 27, 0)), clear(box(-3, 18, 1.8, 27, 0))
    rows = [line((11.2, y), (22.2, y), heavy=2.4) for y in (5, 12, 19)]
    for part in one + two:
        part.more['heavy'] = 2.2
    return Icon(one, two, flat, rows, sign=True)
