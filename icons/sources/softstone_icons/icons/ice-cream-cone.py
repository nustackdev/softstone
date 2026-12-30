"""A scoop with its rim on a pointed cone."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'ice-cream-cone'
CATEGORY = 'life'
TAGS = 'dessert, sweet, summer, gelato, scoop'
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
    return Icon(
        body([(4.2, 8, .3), (19.8, 8, .3), (12, 24.2, 3.4)]),
        over(Grown(box(5.4, 1.2, 18.6, 11.2, (6.4, 6.4), (6.4, 6.4), 0, 0), box(3, 5.6, 21, 11.2, 2.6))),
    )
