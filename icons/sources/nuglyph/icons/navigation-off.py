"""Off: the arrow head of navigation, struck through. Outlined, two barbs are left below the slash."""
from nuglyph.parts import *

LUCIDE = 'navigation-off'
CATEGORY = 'things'
TAGS = 'no direction, gps off, no location'
STATUS = 'draft'


def draw():
    shape = [(24, 0, 3), (17, 23.8, 3), (11.8, 12.2, 1.4), (.2, 7, 3)]
    white = grow(shape, -LINE)
    for k in (3, 1, 0):
        shape = blunt(shape, k, 2.6, 2.4)
    return Icon(
        body(shape, white=white),
        opening(grow([(24, 0), (14.2, 33.3), (-9.3, 9.8)], -LINE)),      # the notch would clot beside the slash
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
