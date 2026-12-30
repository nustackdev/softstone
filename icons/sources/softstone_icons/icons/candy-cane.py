"""A thick hook with stripes across it."""
from softstone_icons.parts import *
from softstone_icons.pen import cut, stroke

LUCIDE = 'candy-cane'
CATEGORY = 'life'
TAGS = 'christmas, sweet, sugar, holiday, peppermint'
STATUS = 'approved'


class Tube(body):
    """a thick line as a body, `wide` across"""

    def __init__(self, *points, wide):
        super().__init__(list(points))
        self.wide = wide

    def solid(self):
        return stroke(self.points, self.wide, end=1.6)

    def ring(self):
        return cut(self.solid(), stroke(self.points, self.wide - 2 * LINE, (-LINE, -LINE)))


def draw():
    return Icon(
        Tube((3.8, 20.8), (12.6, 4.2, (5, 2.8)), (19.8, 4.2, (3.4, 3)), (19.8, 12.8), wide=6),
        line((3, 14), (10, 17.4)), line((6, 8.4), (13, 11.8)), line((12.6, 1), (14.2, 8)), line((16, 8.4), (23.6, 6.8)),
    )
