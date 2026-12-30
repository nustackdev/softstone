"""A true ring with bites out of its edge."""
from softstone_icons.parts import *
from softstone_icons.pen import cut, outline

LUCIDE = 'donut'
CATEGORY = 'life'
TAGS = 'food, doughnut, dessert, sweet, snack, bakery'
STATUS = 'approved'
CURVE = 'a ring of dough is round all the way, with our curve it is a tile with a square hole'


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
        Bitten(wheel(12, 12, 10.9), wheel(17.4, 1.8, 3.6), wheel(22.4, 6.8, 3.6), wheel(21.6, 2.6, 3)),
        hole(wheel(11.6, 12.4, 3.6)),
    )
