"""A low board that points to the right, in the middle of its post."""
from softstone_icons.parts import *

LUCIDE = 'milestone'
CATEGORY = 'arrows'
TAGS = 'signpost, goal, direction, stage, roadmap'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 1.2), (12, 6), ink=True), line((12, 13.5), (12, 22.8), ink=True),
        body([(1.5, 5, 3.4), (17, 5, 2.4), (23.6, 9.75, 2.2), (17, 14.5, 2.4), (1.5, 14.5, 3.4)]),
    )
