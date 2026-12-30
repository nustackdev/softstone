"""One wide front with a round window under its gable, two tall ones and an open door."""
from softstone_icons.parts import *

LUCIDE = 'university'
CATEGORY = 'things'
TAGS = 'college, campus, education, academy'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.5, 22.7, 1.6), (1.5, 8, 2.8), (5.6, 8, 1.4), (12, 1, 3.4)])),
        dot(12, 9.3, 1.7),
        line((6, 13), (6, 18.6)), line((18, 13), (18, 18.6)),
        line((9.6, 22.7), (9.6, 16, 1.8), (14.4, 16, 1.8), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
