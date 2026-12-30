"""The die of `dices` from the front, with four pips."""
from softstone_icons.parts import *

LUCIDE = 'dice-4'
CATEGORY = 'life'
TAGS = 'die, four, game, random, chance, luck, roll'
STATUS = 'approved'


def draw():
    return Icon(square(), [dot(x, y, 1.6) for x, y in ((7, 7), (17, 7), (7, 17), (17, 17))])
