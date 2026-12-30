"""A small round crown on a broad one, with its branches inside."""
from softstone_icons.parts import *

LUCIDE = 'shrub'
CATEGORY = 'things'
TAGS = 'bush, plant, tree, garden, nature'
STATUS = 'approved'
CURVE = 'two round lobes, with our curve it is a jar'


def draw():
    return Icon(
        body([arc(12, 6.8, 5.7, 206, 334), (17.58, 5.66, 1.3), arc(12, 12.2, 8.6, -39, 219),
              (6.42, 5.66, 1.3)]),
        line((12, 19.8), (12, 22.8), ink=True),
        line((12, 19.8), (12, 8.4), ink=False, filled=((12, 17.4), (12, 8.4))),
        line((8, 11.6), (12, 15.6)), line((15.6, 10), (12, 13.6)),
    )
