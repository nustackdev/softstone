"""An uneven rock, three edges meet on its face."""
from nuglyph.parts import *

LUCIDE = 'stone'
CATEGORY = 'things'
TAGS = 'rock, boulder, mineral, solid, heavy'
STATUS = 'draft'


def draw():
    return Icon(
        body([(7.4, 1, 3), (18.4, 3.2, 3), (23, 16.2, 3), (12, 23.6, 3.2), (.6, 15.6, 3.4)]),
        line((11.4, 2.4), (13.4, 11.8, 1.4), (16.2, 20)), line((13.6, 12), (21, 12)),
    )
