"""The tube of thermometer beside the left half of a snowflake."""
from nuglyph.parts import *
from nuglyph.pen import add, cut, outline

LUCIDE = 'thermometer-snowflake'
CATEGORY = 'things'
TAGS = 'cold, frost, winter, freeze, weather'
STATUS = 'draft'
ALLOWED = {'thick': 'the arms of the flake cross in one point'}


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
    x, y, s = 17.6, 17.6, .84       # s is the size of the flake, its middle stands at (9.8, 11.4)

    def flake(points, k):
        return line(*[(9.8 + (a - 12) * s, 11.4 + (b - 12) * s) for a, b in turn(points, -60 * k)], ink=True)

    return Icon(
        Grown(round_form(x, y, 5.2), box(x - 3, 1, x + 3, y, 3, 3, 0, 0)),
        Space(*box(x - 1, 3, x + 1, 9, 1, 1, .7, .7)),
        dot(x, y, 1.4, ink=True),
        flake([(8.8, 1.8), (12, 5.6), (12, 18.4), (8.8, 22.2)], 0),
        [[flake([(12, 12), (12, 5.6)], k), flake([(8.8, 1.8), (12, 5.6), (15.2, 1.8)], k)] for k in (1, 2)],
    )
