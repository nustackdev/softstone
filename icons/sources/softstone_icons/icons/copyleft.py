"""The c of `copyright`, mirrored."""
from softstone_icons.parts import *

LUCIDE = 'copyleft'
CATEGORY = 'status'
TAGS = 'rights, license, open source, free, legal'
STATUS = 'approved'


def draw():
    c = [(15.9, 10.2), (15.9, 7.4, (2.8, 3.6)), (8.2, 7.4, (4.1, 4.6)), (8.2, 16.6, (4.6, 4.1)),
         (15.9, 16.6, (3.6, 2.8)), (15.9, 13.8)]
    return Icon(circle(), line(*[(24 - p[0], *p[1:]) for p in c]))
