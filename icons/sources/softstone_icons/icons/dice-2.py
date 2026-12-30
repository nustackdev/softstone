"""The die of `dices` from the front, with two pips."""
from softstone_icons.parts import *

LUCIDE = 'dice-2'
CATEGORY = 'life'
TAGS = 'die, two, game, random, chance, luck, roll'
STATUS = 'approved'


def draw():
    return Icon(square(), [dot(x, y, 1.6) for x, y in ((17, 7), (7, 17))])
