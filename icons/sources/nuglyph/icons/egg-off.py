"""Off: the egg under the slash."""
from nuglyph.parts import *

LUCIDE = 'egg-off'
CATEGORY = 'life'
TAGS = 'egg free, vegan, allergy, no eggs'
STATUS = 'draft'


def draw():
    return Icon(
        body(mirror([(5.2, 22.9, (6.8, 4.4)), (3, 13.6, (4.9, 7)), (7.2, 1.1, (5.9, 4.8))])),
        clear(box(17, 13.4, 24, 18, 0)), slash(),
    )
