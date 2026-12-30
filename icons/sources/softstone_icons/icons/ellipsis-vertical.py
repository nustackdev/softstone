"""Three dots, one above the other. They grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'ellipsis-vertical'
CATEGORY = 'signs'
TAGS = 'more, menu, options, actions, kebab'
STATUS = 'approved'


class Growing(body):
    """a dot of 2.7, and of 3.6 when filled"""

    def ring(self):
        return outline(grow(self.points, -.45))


def draw():
    return Icon([Growing(round_form(12, y, 1.8)) for y in (5, 12, 19)], sign=True)
