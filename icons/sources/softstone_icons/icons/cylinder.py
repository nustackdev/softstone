"""The can of database, with its lid only."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'cylinder'
CATEGORY = 'things'
TAGS = 'shape, geometry, 3d, tube, can'
STATUS = 'approved'
CURVE = 'a round lid seen from the side is an ellipse, with our curve it is a folded sheet'


def draw():
    can = body([Arc(12, 5.8, 9.5, 4.7, 180, 360), Arc(12, 18.2, 9.5, 4.7, 0, 180)])
    return Icon(can, line(Arc(12, 5.8, 8.5, 3.7, 180, 0), filled=[Arc(12, 4.6, 12, 5.2, 162, 18)]))
