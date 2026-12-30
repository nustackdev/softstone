"""The can of database, and a bolt in its lower right corner, solid in both states. It is slimmer than zap and leans, or
it would be a star at 16."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'database-zap'
CATEGORY = 'code'
TAGS = 'fast, trigger, query, live, power'
STATUS = 'approved'
CURVE = 'a round lid seen from the side is an ellipse, with our curve it is a folded sheet'


def can():
    """database, with its cuts where they lie there when filled"""
    def front(y, moved):
        return line(Arc(12, y, 8.5, 3.7, 180, 0), filled=[Arc(12, y - 1.5 + moved, 12, 5.2, 162, 18)])
    return [body([Arc(12, 5.8, 9.5, 4.7, 180, 360), Arc(12, 18.2, 9.5, 4.7, 0, 180)]), front(5.8, -.6), front(12, .4)]


def draw():
    x, y = 18.2, 18.05
    bolt = dot(x, y, ink=True)
    half = [(x + 2.4, y - 7.55, .5), (x + .9, y - 1.5, .5), (x + 4.3, y - 1.5, .9)]
    shape = half + turn(half, 180, x, y)
    for i in (5, 3, 2, 0):
        shape = blunt(shape, i, 3.05 if i in (0, 3) else 1.1, 1)
    bolt.points = shape
    return Icon(can(), clear(box(12.6, 11.55, 27, 27, 1.6, 0, 0, 0)), bolt)
