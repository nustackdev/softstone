"""A c in a round body."""
from softstone_icons.parts import *

LUCIDE = 'copyright'
CATEGORY = 'status'
TAGS = 'rights, license, legal, protected'
STATUS = 'approved'


def draw():
    c = [(15.9, 10.2), (15.9, 7.4, (2.8, 3.6)), (8.2, 7.4, (4.1, 4.6)), (8.2, 16.6, (4.6, 4.1)),
         (15.9, 16.6, (3.6, 2.8)), (15.9, 13.8)]
    return Icon(circle(), line(*c))
