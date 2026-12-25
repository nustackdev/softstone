"""A thick ring with a bite at the upper right."""
from nuglyph.parts import *
from nuglyph.pen import cut, outline

LUCIDE = 'donut'
CATEGORY = 'life'
TAGS = 'food, doughnut, dessert, sweet, snack, bakery'
STATUS = 'draft'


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
        Bitten(round_form(12, 12, 10.9), round_form(17, 1.4, 3.6), round_form(22.6, 6.8, 3.6), round_form(22, 2.4, 3)),
        hole(round_form(11.6, 12.4, 3.6)),
    )
