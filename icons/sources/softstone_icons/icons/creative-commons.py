"""Two small c in a round body."""
from softstone_icons.parts import *

LUCIDE = 'creative-commons'
CATEGORY = 'status'
TAGS = 'cc, license, rights, share, legal'
STATUS = 'approved'


def draw():
    c = [(10.9, 8.7), (6.7, 8.7, (3.5, 3.3)), (6.7, 15.3, (3.3, 3.5)), (10.9, 15.3)]
    return Icon(circle(), line(*c), line(*move(c, 7.2, 0)))
