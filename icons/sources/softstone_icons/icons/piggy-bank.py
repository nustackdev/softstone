"""A fat round body. A blunt ear, a snout and two short legs grow out of it, a tail and an eye."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'piggy-bank'
CATEGORY = 'life'
TAGS = 'savings, money, budget, coins, bank'
STATUS = 'approved'


class Grown(body):
    """a body and what grows out of it as one form, with one white inside"""

    def __init__(self, whole, *limbs):
        super().__init__(whole)
        self.limbs = limbs

    def together(self, by=0):
        out = outline(grow(self.points, by) if by else self.points)
        for limb in self.limbs:
            out = add(out, outline(grow(limb, by) if by else limb))
        return out

    def solid(self):
        return self.together()

    def ring(self):
        return cut(self.solid(), self.together(-LINE))


def draw():
    ear = [(8.2, 11, 0), (14.6, 1.9, 1.7), (18.2, 1.9, 1.6), (18.6, 11, 0)]
    snout = box(14, 9.2, 22.9, 15.4, 0, 1.6, 1.6, 0)
    legs = [box(x, 12, x + 5.6, 21.9, 0, 0, 1.4, 1.4) for x in (5.5, 12.9)]
    return Icon(
        Grown(round_form(12.2, 12, 8, 7.4), ear, snout, *legs),
        line((2, 5.8), (2.2, 10.2, 1.8), (5.2, 10.6), ink=True),
        dot(15, 10.2),
    )
