"""The axes of the other charts and five equal dots, which grow a little when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'chart-scatter'
CATEGORY = 'media'
TAGS = 'graph, statistics, points, distribution, plot'
STATUS = 'approved'


class Growing(body):
    """the dot of ellipsis"""

    def ring(self):
        return outline(grow(self.points, -.35))


def draw():
    dots = (8.2, 6.6), (12.8, 11.2), (19.6, 5), (8.4, 16), (18.4, 14.6)
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)),
                [Growing(round_form(x, y, 1.85)) for x, y in dots], sign=True)
