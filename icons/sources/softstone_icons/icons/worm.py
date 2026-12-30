"""A long body in one swing, with two feelers."""
from softstone_icons.parts import *
from softstone_icons.pen import cut, stroke

LUCIDE = 'worm'
CATEGORY = 'life'
TAGS = 'animal, earth, garden, bait, malware'
STATUS = 'approved'


class Tube(body):
    """a line so thick that it is a body"""
    def solid(self):
        return stroke(self.points, 6.2, end=2.8)

    def ring(self):
        return cut(self.solid(), stroke(self.points, 2.2, (-2, -2), .9))


def draw():
    return Icon(
        line((18.4, 15.6), (20.2, 11.4), ink=True), line((19, 17.6), (22.6, 19.6), ink=True),
        Tube([(2.1, 7.4), (6.8, 4.2, 2.8), (12.8, 5.2, 3.4), (9.6, 17, 4.2), (15.2, 19.7, 3.2), (20, 16.4)]),
    )
