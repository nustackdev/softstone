"""The nib of a fountain pen with its slit and hole, on a holder."""
from softstone_icons.parts import *

LUCIDE = 'pen-tool'
CATEGORY = 'writing'
TAGS = 'vector, bezier, path, draw, nib'
STATUS = 'approved'
ALLOWED = {'thick': 'the slit and both edges of the nib meet in its point'}


def slanted(points):
    """drawn upright with its point at (12, 0), then laid into the box"""
    return turn(move(points, -10, 2), -45, 2, 2)


def draw():
    nib = mirror([(8.2, 18, 1.4), (3.2, 10.6, 3), (12, -2.2, 0)])
    return Icon(
        body(slanted(blunt(nib, 2, 2.4)), white=slanted(blunt(grow(nib, -LINE), 2, 2.7, .8))),
        line(*slanted([(12, 2.4), (12, 11)]), filled=slanted([(12, 3.6), (12, 11)])),
        dot(*slanted([(12, 11)])[0], 2),
        body(slanted(box(7.6, 20, 16.4, 25.9, 1.6, 1.6, 2.6, 2.6))),
    )
