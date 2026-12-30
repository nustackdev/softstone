"""Three rows, and a dot at the end of each. Both grow when filled."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'table-of-contents'
CATEGORY = 'layout'
TAGS = 'index, chapters, outline, headings'
STATUS = 'approved'


class Growing(body):
    """a dot of 2.7, and of 3.6 when filled"""

    def ring(self):
        return outline(grow(self.points, -.45))


def draw():
    return Icon([(line((2.5, y), (16, y)), Growing(round_form(20.6, y, 1.8))) for y in (5, 12, 19)], sign=True)
