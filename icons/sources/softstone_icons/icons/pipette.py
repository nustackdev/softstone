"""A full bulb and a thick collar on a glass tube with a blunt tip. Filled, the tube is full up to its level."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'pipette'
CATEGORY = 'things'
TAGS = 'color picker, eyedropper, sample'
STATUS = 'approved'


def laid(points):
    """drawn standing around x = 0, then laid to the upper right"""
    return turn(move(points, 12, 12), 45)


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
        return cut(self.solid(), self.together(-LINE - .06))


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body(laid([(-2.9, -5, .3), (2.9, -5, .3), (2.9, 9.4, 2.4), (2.3, 13.1, 1.6), (-2.3, 13.1, 1.6),
                   (-2.9, 9.4, 2.4)])),
        clear(laid(box(-5.9, -7.1, 5.9, -1.3, 2.2))),
        Grown(laid(box(-3.5, -13.7, 3.5, -2, (4.4, 3.4), (3.4, 4.4), .3, .3)), laid(box(-5.9, -7.1, 5.9, -1.3, 2.2))),
        Space(*laid(box(-.9, .4, .9, 5, .7))),
    )
