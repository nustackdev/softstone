"""Four fingers folded side by side, a thumb across them, a wrist."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'hand-fist'
CATEGORY = 'people'
TAGS = 'power, strength, punch, solidarity, protest'
STATUS = 'approved'


class Hand(body):
    """the fingers and the palm as one form. `points` is the palm"""

    def __init__(self, palm, fingers, white):
        super().__init__(palm)
        self.fingers, self.inside = fingers, white

    def solid(self):
        out = outline(self.points)
        for f in self.fingers:
            out = add(out, outline(f))
        return out

    def ring(self):
        out = cut(self.solid(), outline(self.inside))
        for f in self.fingers:
            out = cut(out, outline(grow(f, -LINE)))
        return out


def draw():
    palm = [(2.2, 9), (21.8, 9), (21.8, 16, 4.4), (17.8, 22.8, 1.4), (6.2, 22.8, 1.4), (2.2, 16, 4.4)]
    fingers = [box(x, top, x + 6.1, 11.5, (3, 2.8), (2.8, 3), 0, 0)
               for x, top in ((2.2, 2.4), (6.7, 1.2), (11.2, 1.2), (15.7, 2.4))]
    return Icon(
        Hand(palm, fingers, [(4.2, 9), (19.8, 9), (19.8, 15.6, 3.2), (16.4, 20.8, .7), (7.6, 20.8, .7),
                             (4.2, 15.6, 3.2)]),
        [line((x, 5), (x, y), filled=((x, 0), (x, 7.6)), heavy=1.6) for x, y in ((7.5, 11), (12, 11), (16.5, 9))],
        line((3.2, 11), (14.4, 11, 2.6), (14.4, 16.4, 2.6), (8, 16.4), hinge=(2.4, 0)),
    )
