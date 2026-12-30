"""One dot. It grows when filled, as in `ellipsis`."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'dot'
CATEGORY = 'status'
TAGS = 'point, bullet, unread, marker, period'
STATUS = 'approved'
ALLOWED = {'thick': 'a dot that stands alone is no line'}


class Growing(body):
    """a dot of 4.2, and of 5.2 when filled"""

    def ring(self):
        return outline(grow(self.points, -.5))


def draw():
    return Icon(Growing(round_form(12, 12, 2.6)), sign=True)
