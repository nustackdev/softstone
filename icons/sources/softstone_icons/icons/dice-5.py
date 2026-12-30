"""The die of `dices` from the front, with five pips."""
from softstone_icons.parts import *

LUCIDE = 'dice-5'
CATEGORY = 'life'
TAGS = 'die, five, game, random, chance, luck, roll'
STATUS = 'approved'


def draw():
    return Icon(square(), [dot(x, y, 1.6) for x, y in ((7, 7), (17, 7), (12, 12), (7, 17), (17, 17))])
