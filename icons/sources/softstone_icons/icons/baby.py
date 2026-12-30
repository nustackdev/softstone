"""A full face with small ears and one curl that hangs from the crown."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'baby'
CATEGORY = 'people'
TAGS = 'child, infant, kid, newborn'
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
        Grown(round_form(12, 12, 9.6, 10.2), box(1, 9.4, 23, 15, 2.6)),
        line((14.6, 2.8), (14.6, 7.6, 2.4), (10.4, 7.6, 1.8), (10.4, 5.4), hinge=(1.9, 0)),
        dot(8.4, 12.2), dot(15.6, 12.2),
        line((8.4, 15.8), (12, 18, 4), (15.6, 15.8)),
    )
