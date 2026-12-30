"""Three full puffs over a straight band."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'chef-hat'
CATEGORY = 'life'
TAGS = 'cook, kitchen, restaurant, recipe, chef'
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
        Grown(box(5, 6.6, 19, 22.7, .3, .3, 2.4, 2.4), round_form(6.6, 9.4, 5.4), round_form(17.4, 9.4, 5.4),
              round_form(12, 6.6, 5.4)),
        line((5, 17.4), (19, 17.4)),
    )
