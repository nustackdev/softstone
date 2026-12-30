"""A gable with a flag on its top, between two flat wings."""
from softstone_icons.parts import *

LUCIDE = 'school'
CATEGORY = 'things'
TAGS = 'education, class, learning, campus'
STATUS = 'approved'


def draw():
    hall = mirror([(5, 22.7, .3), (5, 12.8, 1.8), (12, 7.8, 2.6)])
    flag = dot(12, 12, ink=True)
    flag.points = box(11, 1.2, 18, 5.8, .6, 1.2, 1.2, .3)
    return Icon(
        line((12, 1.6), (12, 10), ink=True), flag,
        body(box(1, 14.2, 8, 22.7, 2, 0, 0, 1.6)), body(box(16, 14.2, 23, 22.7, 0, 2, 1.6, 0)),
        clear(hall), body(hall),
        line((9.6, 22.7), (9.6, 16.8, 1.8), (14.4, 16.8, 1.8), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
