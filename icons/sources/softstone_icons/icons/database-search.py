"""The can of database, and the lens of package-search in its lower right corner."""
from softstone_icons.parts import *
from softstone_icons.pen import Arc

LUCIDE = 'database-search'
CATEGORY = 'code'
TAGS = 'find, query, look up, data, sql'
STATUS = 'approved'
CURVE = 'a round lid seen from the side is an ellipse, with our curve it is a folded sheet'


def can():
    """database, with its cuts where they lie there when filled"""
    def front(y, moved):
        return line(Arc(12, y, 8.5, 3.7, 180, 0), filled=[Arc(12, y - 1.5 + moved, 12, 5.2, 162, 18)])
    return [body([Arc(12, 5.8, 9.5, 4.7, 180, 360), Arc(12, 18.2, 9.5, 4.7, 0, 180)]), front(5.8, -.6), front(12, .4)]


def draw():
    x, y, r = 17.4, 17.4, 2.9
    edge = r * REACH / math.sqrt(2)
    return Icon(
        can(), clear(box(11.9, 11.55, 27, 27, 1.6, 0, 0, 0)),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 4.8, y + 4.8), ink=True),
    )
