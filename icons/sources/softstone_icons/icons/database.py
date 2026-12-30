"""A can: the front edge of its lid and one band, both the same half ellipse. Filled, the cuts are flatter at the sides,
so they run out of the body, and moved a little, so the three parts look equal."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'database'
CATEGORY = 'code'
TAGS = 'data, storage, server, table'
STATUS = 'approved'
CURVE = 'a round lid seen from the side is an ellipse, with our curve it is a folded sheet'


def draw():
    def front(y, moved):
        return line(Arc(12, y, 8.5, 3.7, 180, 0), filled=[Arc(12, y - 1.5 + moved, 12, 5.2, 162, 18)])
    can = body([Arc(12, 5.8, 9.5, 4.7, 180, 360), Arc(12, 18.2, 9.5, 4.7, 0, 180)])
    return Icon(can, front(5.8, -.6), front(12, .4))
