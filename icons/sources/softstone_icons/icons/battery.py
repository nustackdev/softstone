"""A cell and its pole."""
from softstone_icons.parts import *

LUCIDE = 'battery'
CATEGORY = 'media'
TAGS = 'power, charge, energy'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 5.5, 18.5, 18.5, FIRM, FIRM, 4, FIRM)), line((21.7, 9.5), (21.7, 14.5), heavy=2.4))
