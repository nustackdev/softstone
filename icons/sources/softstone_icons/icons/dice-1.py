"""The die of `dices` from the front, with one pip. Alone, it is larger."""
from softstone_icons.parts import *

LUCIDE = 'dice-1'
CATEGORY = 'life'
TAGS = 'die, one, game, random, chance, luck, roll'
STATUS = 'approved'


def draw():
    return Icon(square(), dot(12, 12, 2.3))
