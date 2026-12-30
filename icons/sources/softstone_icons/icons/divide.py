"""A level line between two dots. They grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'divide'
CATEGORY = 'signs'
TAGS = 'division, ratio, math, calculate'
STATUS = 'approved'


class Growing(body):
    """a dot of 3.4, and of 4.2 when filled"""

    def ring(self):
        return outline(grow(self.points, -.4))


def draw():
    return Icon(Growing(round_form(12, 5.5, 2.1)), line((4, 12), (20, 12)), Growing(round_form(12, 18.5, 2.1)),
                sign=True)
