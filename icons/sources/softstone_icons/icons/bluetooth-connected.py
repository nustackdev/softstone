"""The rune of bluetooth and a short line on each side."""
from softstone_icons.parts import *

LUCIDE = 'bluetooth-connected'
CATEGORY = 'code'
TAGS = 'wireless, paired, connection, device'
STATUS = 'approved'
ALLOWED = {'thick': 'both slants cross the stem in one point'}


def draw():
    rune = [(6.2, 6.2), (17.2, 17.2, 1.5), (12, 22.4, 1.7), (12, 1.6, 1.7), (17.2, 6.8, 1.5), (6.2, 17.8)]
    return Icon(line(*rune, heavy=2.4), line((1.5, 12), (5.5, 12), heavy=2.4), line((18.5, 12), (22.5, 12), heavy=2.4),
                sign=True)
