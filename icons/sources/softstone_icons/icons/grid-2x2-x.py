"""Three cells of grid-2x2, and an x in place of the fourth."""
from softstone_icons.parts import *

LUCIDE = 'grid-2x2-x'
CATEGORY = 'layout'
TAGS = 'table, remove, delete cell, clear'
STATUS = 'approved'
ALLOWED = {'silhouette': 'the line round the empty cell is white when filled, or the three cells are not equal'}


def draw():
    return Icon(
        body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 13, 2), (13, 13), (13, 22.5, 2), (1.5, 22.5, FIRM)]),
        line((12, 2.5), (12, 21.5)),
        line((2.5, 12), (21.5, 12)),
        badge('x'),
    )
