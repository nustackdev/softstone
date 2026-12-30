"""A quill: a full vane, a shaft that runs out of it, one barb. Filled, one cut at the barb."""
from softstone_icons.parts import *

LUCIDE = 'feather'
CATEGORY = 'writing'
TAGS = 'quill, light, write, bird'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both edges of the vane meet in one corner'}


def draw():
    return Icon(
        body([(4.6, 19.4, 1.6), (4.6, 11, (5.6, 5)), (13.2, 2, (5.6, 3.6)), (22, 2, 5.2), (22, 10.8, (3.6, 5.6)),
              (13, 19.4, (5, 5.6))]),
        line((1.9, 22.1), (5.6, 18.4), ink=True),
        line((5.2, 18.8), (15.8, 8.2), ink=False, filled=((11.4, 12.8), (20.6, 12.8))),
        line((11.2, 12.8), (20.2, 12.8), filled=((11.4, 12.8), (20.6, 12.8))),
    )
