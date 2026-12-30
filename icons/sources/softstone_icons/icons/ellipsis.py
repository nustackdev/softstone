"""Three dots. They grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'ellipsis'
CATEGORY = 'signs'
TAGS = 'more, menu, options, actions'
STATUS = 'approved'


class Growing(body):
    """a dot of 2.7, and of 3.6 when filled"""

    def ring(self):
        return outline(grow(self.points, -.45))


def draw():
    return Icon([Growing(round_form(x, 12, 1.8)) for x in (5, 12, 19)], sign=True)
