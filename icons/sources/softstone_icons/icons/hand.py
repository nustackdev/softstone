"""An open hand: four fingers with soft tips and a thumb that leans away."""
from softstone_icons.parts import *
from softstone_icons.pen import add, cut, outline

LUCIDE = 'hand'
CATEGORY = 'people'
TAGS = 'stop, wait, high five, raise hand, palm'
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
    fingers = [box(x, top, x + 5.75, 14, (3.4, 2.87), (2.87, 3.4), 0, 0)
               for x, top in ((6, 2.2), (9.75, 1.2), (13.5, 2.3), (17.25, 4.6))]
    cuts = [seam((x, 0), (x, 11.2), longer=0) for x in (9.75, 14.25, 18.75)]
    return Icon(Hand(palm, fingers, white), cuts)
