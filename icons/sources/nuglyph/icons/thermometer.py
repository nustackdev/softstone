"""A tube on a wide bulb beside its scale. Filled, it is full up to its level."""
from nuglyph.parts import *
from nuglyph.pen import add, cut, outline

LUCIDE = 'thermometer'
CATEGORY = 'things'
TAGS = 'temperature, heat, weather, fever'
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
    x, y = 9.4, 17
    return Icon(
        Grown(round_form(x, y, 5.9), box(x - 3, 1, x + 3, y, 3, 3, 0, 0)),
        Space(*box(x - 1, 3, x + 1, 9, 1, 1, .7, .7)),
        dot(x, y, 1.7, ink=True),
        line((15.4, 3.8), (20, 3.8)), line((15.4, 8.3), (20, 8.3)),
    )
