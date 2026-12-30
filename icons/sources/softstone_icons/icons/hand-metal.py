"""The hand of `hand` with two fingers up and two folded."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'hand-metal'
CATEGORY = 'people'
TAGS = 'rock, horns, music, concert, gesture'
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
    palm = [(6, 11), (23, 11), (23, 22.8, 8.5), (7.45, 22.8, 4), (1.05, 16.4, 1.9), (5, 12.45, .7), (6, 13.45, .6)]
    white = [(8, 11.4), (21, 11.4), (21, 20.8, 6.6), (8.28, 20.8, 3), (3.88, 16.4, .7), (5, 15.27, .7),
             (6.9, 17.17, .6), (8, 16.07, .6)]
    fingers = [box(x, top, x + wide, 14, (2.7, 2.5), (2.5, 2.7), 0, 0)
               for x, top, wide in ((6, 1.2, 5.6), (10, 7.4, 5.5), (13.5, 7.4, 5.5), (17.4, 1.2, 5.6))]
    return Icon(Hand(palm, fingers, white), seam((14.5, 6), (14.5, 11.2), longer=0))
