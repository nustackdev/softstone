"""Three tracks, each parted beside its handle. The handles fill, the tracks stay thin."""
from softstone_icons.parts import *

LUCIDE = 'sliders-horizontal'
CATEGORY = 'layout'
TAGS = 'filter, settings, controls, adjust, options'
STATUS = 'approved'


def draw():
    return Icon(
        line((2, 5.5), (10.4, 5.5)), line((14, 5.5), (22, 5.5)), line((14, 2.5), (14, 8.5), heavy=4),
        line((2, 12), (8, 12)), line((11.6, 12), (22, 12)), line((8, 9), (8, 15), heavy=4),
        line((2, 18.5), (12.4, 18.5)), line((16, 18.5), (22, 18.5)), line((16, 15.5), (16, 21.5), heavy=4),
    )
