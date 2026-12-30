"""A head that narrows to its nose, between two large round ears. The ears are open when outlined."""
from softstone_icons.parts import *

LUCIDE = 'rat'
CATEGORY = 'life'
TAGS = 'mouse, rodent, animal, pest'
STATUS = 'approved'


def draw():
    face = mirror([(12, 23.8, 3.4), (3.4, 16.6, (4.4, 3.4)), (4.6, 6, (6, 6.6))])
    return Icon(
        body(round_form(5.4, 6, 4.4, 4.6)), body(round_form(18.6, 6, 4.4, 4.6)),
        clear(face), body(face),
        dot(8.8, 13), dot(15.2, 13), dot(12, 17.2, 1.4, 1.1),
    )
