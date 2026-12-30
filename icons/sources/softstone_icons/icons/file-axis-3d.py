"""A page with three axes that leave one corner."""
from softstone_icons.parts import *

LUCIDE = 'file-axis-3d'
CATEGORY = 'files'
TAGS = '3d, space, coordinates, model'
STATUS = 'approved'
ALLOWED = {'thick': 'the three axes meet in one corner'}


def draw():
    return Icon(page(), line((7.8, 9.4), (7.8, 18, .4), (16.8, 18)), line((7.8, 18), (13, 12.8)))
