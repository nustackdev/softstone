"""A bow from the front with its cabin, on one wave."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'ship'
CATEGORY = 'things'
TAGS = 'boat, cargo, sea, deploy, cruise'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def wave(y):
    """two crests, and the keel over the trough between them"""
    return [(1.9, y + 1.3), (7, y - 1.6, 2.6), (12, y + 1.6, 2.6), (17, y - 1.6, 2.6), (22.1, y + 1.3)]


def draw():
    hull = [(1.5, 12.1, 1.8), (12, 8, 2.4), (22.5, 12.1, 1.8), (18.6, 25, 2), (5.4, 25, 2)]
    y = 20.9
    return Icon(
        line((12, 1.2), (12, 4.6), ink=True),
        body(box(5.5, 3.4, 18.5, 15, 3, 3, 0, 0)), clear(hull), body(hull),
        seam((1.5, 11.1), (12, 7, 2.4), (22.5, 11.1)),
        line((12, 9), (12, 14.4), filled=((12, 7.6), (12, 14.4))),
        clear([(-1, y), *wave(y), (25, y), (25, 27), (-1, 27)]),
        White(*[(-1, y - 3), *wave(y - 3), (25, y - 3), (25, 27), (-1, 27)]),
        line(*wave(y), ink=True),
    )
