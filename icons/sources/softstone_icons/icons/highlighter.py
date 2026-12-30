"""A broad barrel, a neck and a wide tip cut level with the page. Filled, the white lies below the neck."""
from softstone_icons.parts import *

LUCIDE = 'highlighter'
CATEGORY = 'writing'
TAGS = 'marker, mark text, annotate, colour'
STATUS = 'approved'


def draw():
    def slanted(points):
        return turn(move(points, 0, 24), -45, 0, 24)

    barrel = slanted([(13.6, -3.8, 1), (16.2, -5.2, 1.4), (28.2, -5.2, 3), (28.2, 5.2, 3),
                      (16.2, 5.2, 1.4), (13.6, 3.8, 1)])
    return Icon(
        body([(1.5, 17.1, 1.2), *barrel, (7.9, 21.5, 1.4), (1.5, 21.5, 1.2)]),
        line(*slanted([(14.9, -4.6), (14.9, 4.6)]), filled=slanted([(10.5, -3.8), (10.5, 3.8)])),
    )
