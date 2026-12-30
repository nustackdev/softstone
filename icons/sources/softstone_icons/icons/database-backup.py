"""The can of database, and the way back round in a large field at its lower right."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'database-backup'
CATEGORY = 'code'
TAGS = 'restore, history, recovery, snapshot'
STATUS = 'approved'
CURVE = 'a round lid is an ellipse, and the way back turns: a squircle folds one and stops the other'
ALLOWED = {'thick': 'the arc and both lines of the head meet in one corner',
           'silhouette': 'a short wall hangs from the lid when outlined, filled it would be a splinter'}


def can():
    """database, with its cuts where they lie there when filled"""
    def front(y, moved):
        return line(Arc(12, y, 8.5, 3.7, 180, 0), filled=[Arc(12, y - 1.5 + moved, 12, 5.2, 162, 18)])
    return [body([Arc(12, 5.8, 9.5, 4.7, 180, 360), Arc(12, 18.2, 9.5, 4.7, 0, 180)]), front(5.8, -.6), front(12, .4)]


def draw():
    x, y, r, wing = 17.6, 17.6, 4.4, 3.7
    tip = x - r, y - r * (math.sqrt(2) - 1)
    return Icon(
        can(), clear(box(10.2, 10.5, 27, 27, 0)),
        seam((10.2, 10.2), (23, 10.2), longer=0),
        seam((14, 8.9), (23, 8.9), longer=0),      # no thin strip above the arrow
        line(arc(x, y, r, 165, -135), (tip[0] + .3, tip[1] - .3), ink=True),
        line((tip[0], tip[1] - wing), (*tip, .8), (tip[0] + wing, tip[1]), ink=True),
    )
