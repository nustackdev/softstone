"""The die of `dices` from the front, with three pips."""
from softstone_icons.parts import *

LUCIDE = 'dice-3'
CATEGORY = 'life'
TAGS = 'die, three, game, random, chance, luck, roll'
STATUS = 'approved'


def draw():
    return Icon(square(), [dot(x, y, 1.6) for x, y in ((17, 7), (12, 12), (7, 17))])
