"""A post with a beam and two wide, shallow bowls. Strings and bowl are one form. When filled the bowl is solid and the
space between the strings stays open."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'scale'
CATEGORY = 'life'
TAGS = 'balance, law, justice, compare'
STATUS = 'approved'
ALLOWED = {
    'thick': 'two strings meet the beam in one point',
    'white': 'the space between two strings runs to a point under the beam',
}


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def side(turned):
    """a bowl and its strings; -1 is the left one"""
    x, rim, half, slope = 12 + 6.75 * turned, 15, 4.25, 3.19 / 9.8
    thick = LINE * math.hypot(1, slope)     # a string, measured level
    top = rim - half / slope                # where the outer edges of both strings would meet

    def wide(y):
        return (y - top) * slope

    bowl = [(x + half, rim, .6), (x, rim + 3, 4.55), (x - half, rim, .6)]
    inner = wide(12.6) - thick
    return [
        body([(x - wide(4.6), 4.6, 0), (x + wide(4.6), 4.6, 0), *bowl], white=grow([(x, top, 0), *bowl], -LINE)),
        Space((x, top + thick / slope, 0), (x + inner, 12.6, .5), (x - inner, 12.6, .5), longer=0),
    ]


def draw():
    return Icon(
        side(-1), side(1),
        line((12, 1.6), (12, 21.8)),
        line((6.8, 21.8), (17.2, 21.8)),
        line((2, 5.2), (22, 5.2), ink=True),
    )
