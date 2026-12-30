"""A long box seen from its corner, with two ribs on its side. Filled, they stop before the floor and move a
little, so the slats are more even."""
from softstone_icons.parts import *

LUCIDE = 'container'
CATEGORY = 'code'
TAGS = 'docker, shipping, cargo, freight, deploy'
STATUS = 'approved'


def draw():
    return Icon(
        body(blunt([
            (14.2, .6, 2.8), (23, 6, 2.4), (23, 16.4, 2.6), (10.2, 23.9, 0), (1, 18.4, 2.4), (1, 8.4, 2.4),
        ], 3, 2, 2.6)),
        line((1.6, 9), (10.2, 14.2, 1.4), (22.4, 7)),
        line((10.2, 13.8), (10.2, 22)),
        line((14.2, 11.9), (14.2, 20.2), filled=((14.7, 11.6), (14.7, 18.9))),
        line((18.2, 9.5), (18.2, 17.9), filled=((18.9, 9.1), (18.9, 16.4))),
    )
