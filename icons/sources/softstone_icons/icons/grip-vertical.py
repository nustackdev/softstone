"""Two columns of three dots. They grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'grip-vertical'
CATEGORY = 'signs'
TAGS = 'drag, handle, move, reorder'
STATUS = 'approved'


class Growing(body):
    """a dot of 2.7, and of 3.6 when filled"""

    def ring(self):
        return outline(grow(self.points, -.45))


def draw():
    middles = [(x, y) for x in (8.5, 15.5) for y in (5, 12, 19)]
    return Icon([Growing(round_form(x, y, 1.8)) for x, y in middles], sign=True)
