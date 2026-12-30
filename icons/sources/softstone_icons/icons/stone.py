"""An uneven rock, three edges meet on its face."""
from softstone_icons.parts import *

LUCIDE = 'stone'
CATEGORY = 'things'
TAGS = 'rock, boulder, mineral, solid, heavy'
STATUS = 'approved'


def draw():
    return Icon(
        body([(7.1, .5, 3.8), (19.3, 3.9, 3.8), (23.5, 15.8, 3.8), (12.4, 23.8, 3.8), (.4, 15.5, 4)]),
        line((8.4, 2.6), (13.6, 11.6), (12.4, 21.6), hinge=(1.8, 1.8)),
        line((13.6, 11.6), (21.4, 14.6), hinge=(0, 1.8)),
    )
