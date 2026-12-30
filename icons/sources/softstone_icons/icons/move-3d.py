"""Three axes that leave one corner, two of them with a head. All of it is 2.4 when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'move-3d'
CATEGORY = 'arrows'
TAGS = 'axes, position, translate, space, gizmo'
STATUS = 'approved'
ALLOWED = {'thick': 'the three axes meet in one corner'}


def draw():
    return Icon(
        line((5.6, 3), (5.6, 18.4, .6), (21, 18.4), heavy=2.4), line((5.6, 18.4), (13, 11), heavy=2.4),
        line((2, 6.2), (5.6, 2.6, 1.6), (9.2, 6.2), heavy=2.4),
        line((17.8, 14.8), (21.4, 18.4, 1.6), (17.8, 22), heavy=2.4), sign=True,
    )
