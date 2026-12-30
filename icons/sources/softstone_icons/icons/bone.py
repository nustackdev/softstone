"""A shaft with two round lobes at each end."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'bone'
CATEGORY = 'life'
TAGS = 'dog, food, skeleton, pet, joint'
STATUS = 'approved'
ALLOWED = {'corner': 'inside, the thin wall of the shaft ends blunt where the white of a lobe starts'}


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
    shaft = box(2, 8.7, 22, 15.3, 0)
    lobes = [round_form(x, y, 3.7) for x, y in ((15.6, 4.8), (19.2, 8.4), (8.4, 19.2), (4.8, 15.6))]
    return Icon(Grown(turn(shaft, -45), *lobes))
