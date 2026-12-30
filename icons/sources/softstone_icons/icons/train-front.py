"""A round front with a wide windscreen and two lamps, on splayed rails."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'train-front'
CATEGORY = 'things'
TAGS = 'railway, metro, subway, commute, transport'
STATUS = 'approved'


class Space(seam):
    """a form that is white in the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        line((7.4, 18), (4.6, 22.7), ink=True), line((16.6, 18), (19.4, 22.7), ink=True),
        body(box(3, 1.2, 21, 19, (8.4, 9), (9, 8.4), 4.6, 4.6)),
        line((4, 10.2), (20, 10.2), filled=((9, 7), (15, 7))),
        Space(*box(5.6, 4.2, 18.4, 10.4, 4.4, 4.4, 1.2, 1.2)),
        dot(7.9, 14.1), dot(16.1, 14.1),
    )
