"""Three rows of three dots. They grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'grip'
CATEGORY = 'signs'
TAGS = 'drag, handle, move, apps'
STATUS = 'approved'


class Growing(body):
    """a dot of 2.7, and of 3.6 when filled"""

    def ring(self):
        return outline(grow(self.points, -.45))


def draw():
    return Icon([Growing(round_form(x, y, 1.8)) for y in (5, 12, 19) for x in (5, 12, 19)], sign=True)
