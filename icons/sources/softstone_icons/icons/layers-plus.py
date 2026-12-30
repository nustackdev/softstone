"""The sheets of layers, the two lower ones cut short for a plus."""
from softstone_icons.parts import *

LUCIDE = 'layers-plus'
CATEGORY = 'layout'
TAGS = 'add layer, new level, stack'
STATUS = 'approved'


def draw():
    return Icon(
        [line((1.9, y), (12, y + 5.64, 3.4), (22.1, y)) for y in (11.8, 16.4)],
        badge('plus', 13.2, 9), body([(12, .6, 3.4), (24, 7.3, 2.8), (12, 14, 3.4), (0, 7.3, 2.8)]),
    )
