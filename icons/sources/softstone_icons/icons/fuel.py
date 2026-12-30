"""A pump with its window and the hose that comes round to the nozzle."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'fuel'
CATEGORY = 'things'
TAGS = 'gas, petrol, station, pump, diesel'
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
        line((12, 12.6), (15.9, 12.6, 1.4), (17.4, 14.1, .7), (17.4, 18, 2.1), (21.9, 18, 2.1), (21.9, 8.4, 2),
             (17.7, 3.8), ink=True),
        body(box(2.4, 1.5, 14, 22.5, FIRM, 3, 0, 0)), line((1, 21.6), (15.4, 21.6), ink=True),
        rim((2.8, 9.8), (13.2, 9.8)),
        white(*box(5, 4.4, 11.4, 9.8, 1.4)),
    )
