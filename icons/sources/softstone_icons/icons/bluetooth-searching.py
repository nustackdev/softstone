"""The rune of bluetooth, a dot and a wave."""
from softstone_icons.parts import *

LUCIDE = 'bluetooth-searching'
CATEGORY = 'code'
TAGS = 'wireless, pairing, scan, discover, device'
STATUS = 'approved'
ALLOWED = {'thick': 'both slants cross the stem in one point'}


def draw():
    rune = [(6.2, 6.2), (17.2, 17.2, 1.5), (12, 22.4, 1.7), (12, 1.6, 1.7), (17.2, 6.8, 1.5), (6.2, 17.8)]
    return Icon(line(*move(rune, -3.6, 0), heavy=2.4), dot(15.4, 12, 1.6),
                line((18.8, 7.2), (22.2, 12, 5.4), (18.8, 16.8), heavy=2.4), sign=True)
