"""Off: the bean, struck through. Without its mark, it would be a crumb. The
lower half leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'bean-off'
CATEGORY = 'things'
TAGS = 'no legumes, no soy, allergy, coffee free'
STATUS = 'approved'


def bean():
    """lying, with its mark above. It is laid to the upper right"""
    return mirror([(.9, 19.8, (11.1, 8.6)), (1.2, 4.6, (6.4, 5.4)), (12, 8.4, 5)])


def draw():
    return Icon(
        body(turn(bean(), -45)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
