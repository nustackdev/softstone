"""A die in front of another one that stands on its corner behind it. Both show two pips of one size."""
from softstone_icons.parts import *

LUCIDE = 'dices'
CATEGORY = 'life'
TAGS = 'game, random, chance, luck, roll, dice'
STATUS = 'approved'


def draw():
    x, y = 14.2, 9.8
    return Icon(
        body(turn(box(x - 6.8, y - 6.7, x + 6.8, y + 6.8, 2.8), 45, x, y)),
        clear(turn(box(x - 9, y + 4, x + 9, y + 9, 0), 45, x, y)),
        over(body(box(1.5, 10.5, 13.5, 22.5, 2.6, 2.6, 4, 2.6))),
        [dot(px, py, 1.1) for px, py in ((6.1, 17.9), (8.9, 15.1), (14.16, 6.96), (17.04, 9.84))],
    )
