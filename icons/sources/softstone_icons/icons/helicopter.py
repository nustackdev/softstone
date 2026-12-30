"""A round cabin with its window under one long rotor, a tail and a skid."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'helicopter'
CATEGORY = 'things'
TAGS = 'chopper, flight, aircraft, rescue'
STATUS = 'approved'


class white(seam):
    """a white form of the filled set only"""

    def form(self, *_):
        return outline(self.points)


class rim(line):
    """a line of the outlined set only, a white form takes its place when filled"""

    def when_filled(self):
        return opening(self.points)


def draw():
    return Icon(
        line((6, 2.4), (22.6, 2.4), ink=True), line((14.3, 2.4), (14.3, 8), ink=True),
        line((2, 7.6), (2, 14), ink=True), line((2, 10.8), (7.8, 10.8), ink=True),
        [line((x, 16), (x, 21.4), ink=True) for x in (11.4, 17.2)], line((6.6, 21.6), (21.4, 21.6), ink=True),
        body([(6.8, 6, (6, 5)), (17, 6, (5, 4)), (23, 12.4, (4, 1.6)), (23, 18, 3.4), (6.8, 18, 5.6)]),
        rim((13.6, 7), (13.6, 12.8, 1.6), (22, 12.8)),
        white((13.4, 8.2, 1.2), (16.2, 8.2, 1.2), (19.8, 12.8, 1.2), (13.4, 12.8, 1.2)),
    )
