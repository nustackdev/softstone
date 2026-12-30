"""Three rows, each a dot and a line. Both grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'list'
CATEGORY = 'signs'
TAGS = 'items, bullets, rows'
STATUS = 'approved'


class Growing(body):
    """a dot of 2.7, and of 3.6 when filled"""

    def ring(self):
        return outline(grow(self.points, -.45))


def draw():
    return Icon([(Growing(round_form(3.4, y, 1.8)), line((8, y), (21.5, y))) for y in (5, 12, 19)], sign=True)
