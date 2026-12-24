"""The play triangle in a round body, a little to the right of the middle, where it looks centred. Its left
points are cut."""
from nuglyph.parts import *

LUCIDE = 'circle-play'
CATEGORY = 'status'
TAGS = 'start, run, media, video'
STATUS = 'draft'


def draw():
    play = [(8, 4.8), (18.9, 12, 2.4), (8, 19.2)]
    for k in (2, 0):        # one bend in a point this small would lean over
        play = blunt(play, k, 2.6, 1.2)
    return Icon(circle(), hole(play))
