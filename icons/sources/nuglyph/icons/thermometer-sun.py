"""The tube of thermometer beside the left half of a sun."""
from nuglyph.parts import *
from nuglyph.pen import add, cut, outline

LUCIDE = 'thermometer-sun'
CATEGORY = 'things'
TAGS = 'hot, heat, summer, weather, warm'
STATUS = 'draft'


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


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    x, y = 17.6, 17.6
    return Icon(
        Grown(round_form(x, y, 5.2), box(x - 3, 1, x + 3, y, 3, 3, 0, 0)),
        Space(*box(x - 1, 3, x + 1, 9, 1, 1, .7, .7)),
        dot(x, y, 1.4, ink=True),
        body([(7, 5.4, (4.2, 3.4)), (11.4, 5.4, .85), (11.4, 13.8, .85), (7, 13.8, (3.4, 4.2))]),
        opening(box(8.9, 7.4, 13, 11.8, 0)),
        line((1.2, 9.6), (5, 9.6)),
        line((10.4, 1), (10.4, 3.7)), [line(*turn([(11, 0), (11, 3.2)], a, 11, 9.6)) for a in (-45, -135)],
    )
