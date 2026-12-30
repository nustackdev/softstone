"""A broad leaf, both sides one long bend from tip to tip. The vein runs out as the stem."""
from softstone_icons.parts import *

LUCIDE = 'leaf'
CATEGORY = 'things'
TAGS = 'nature, plant, eco, green'
STATUS = 'approved'
ALLOWED = {'thick': 'the stem, the vein and both edges of the leaf meet in one corner'}


def draw():
    return Icon(
        body([(3.8, 20.2, 2.6), (3.2, 6, (7.6, 8.4)), (23.1, .9, 2), (18, 20.8, (8.4, 7.6))]),
        line((1.9, 22.1), (5.6, 18.4), ink=True),
        line((5, 19), (14, 10), ink=False, filled=((7, 17), (15, 9))),
    )
