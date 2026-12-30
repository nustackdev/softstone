"""A round cookie with a bite at the upper right and chips here and there."""
from softstone_icons.parts import *
from softstone_icons.pen import cut, outline

LUCIDE = 'cookie'
CATEGORY = 'life'
TAGS = 'food, biscuit, chocolate, snack, privacy, consent'
STATUS = 'approved'
CURVE = 'a cookie is round all the way, with our curve it is a tile with a corner off'


class Bitten(body):
    """a body with bites out of its edge. The line follows them"""

    def __init__(self, whole, *bites):
        super().__init__(whole)
        self.bites = bites

    def left(self, by=0):
        out = outline(grow(self.points, -by) if by else self.points)
        for bite in self.bites:
            out = cut(out, outline(grow(bite, by) if by else bite))
        return out

    def solid(self):
        return self.left()

    def ring(self):
        return cut(self.solid(), self.left(LINE))


def draw():
    return Icon(
        Bitten(wheel(12, 12, 10.9), wheel(17, 2, 4.4), wheel(22.2, 7.2, 4.4), wheel(22, 2, 3)),
        [dot(*p) for p in ((8.2, 8.2), (12.8, 12), (6.8, 13.8), (16.2, 15.8), (11, 17.3))],
    )
