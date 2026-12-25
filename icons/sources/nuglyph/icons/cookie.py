"""A round cookie with a bite at the upper right and chips here and there."""
from nuglyph.parts import *
from nuglyph.pen import cut, outline

LUCIDE = 'cookie'
CATEGORY = 'life'
TAGS = 'food, biscuit, chocolate, snack, privacy, consent'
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
        Bitten(round_form(12, 12, 10.9), round_form(16.6, 2.2, 4.2), round_form(22.2, 7.6, 4.2),
               round_form(22, 2.6, 3)),
        [dot(*p) for p in ((8, 8.2), (13, 11.8), (7, 14.8), (15.8, 17), (10.8, 17.7))],
    )
