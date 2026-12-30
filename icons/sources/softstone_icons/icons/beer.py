"""A mug under three curls of foam."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'beer'
CATEGORY = 'life'
TAGS = 'drink, bar, pub, mug, cheers'
STATUS = 'approved'
CURVE = 'foam is made of round bubbles, with our curve it is a lid'


class Foam(body):
    """a body and the curls that grow out of it as one form"""

    def __init__(self, whole, *curls):
        super().__init__(whole)
        self.curls = curls

    def together(self, by=0):
        out = outline(grow(self.points, by) if by else self.points)
        for curl in self.curls:
            out = add(out, outline(grow(curl, by) if by else curl))
        return out

    def solid(self):
        return self.together()

    def ring(self):
        return cut(self.solid(), self.together(-LINE))


def draw():
    return Icon(
        Foam(box(3, 3.4, 17, 9, 0), wheel(4.6, 5, 3.4), wheel(10, 4.4, 3.4), wheel(15.6, 4.9, 3.6)),
        body(box(3, 7, 17, 22.6, 0, 0, 4.4, 4.4)),
        line((1.2, 8), (19.2, 8)),
        line((16, 12.6), (21.6, 12.6, 2.6), (21.6, 18.6, 2.6), (16, 18.6), ink=True),
    )
