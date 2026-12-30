"""A pencil across a ruler, corner to corner. The ruler keeps one tick on each side."""
from softstone_icons.parts import *

LUCIDE = 'pencil-ruler'
CATEGORY = 'writing'
TAGS = 'design, drafting, tools, measure'
STATUS = 'approved'


def slanted(points):
    """drawn lying on the x axis from its point on, then laid into the box"""
    return turn(move(points, 1, 23), -45, 1, 23)


def draw():
    w = 3.1  # half the width of the pencil
    shape = [(-.6, 0, 0), (7, -w, 1.2), (28, -w, 2.6), (28, w, 2.6), (7, w, 1.2)]
    white = grow(shape, -LINE)
    white[0][2] = .8
    return Icon(
        body(turn(box(-.3, 7.8, 24.3, 16.2, 2.6, 2.6, 2.6, 2.6), 45)),
        [line(*turn([(x, 8.8), (x, 11.6)], 45), filled=turn([(on, 8.8), (on, 11.6)], 45), heavy=1.5)
         for x, on in ((4.4, 3.8), (19.6, 20.2))],
        over(body(slanted(blunt(shape, 0, 2)), white=slanted(white))),
        line(*slanted([(21.6, -w), (21.6, w)])),
    )
