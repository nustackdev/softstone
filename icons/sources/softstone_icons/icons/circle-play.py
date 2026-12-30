"""The play triangle in a round body, a little to the right of the middle, where it looks centred."""
from softstone_icons.parts import *

LUCIDE = 'circle-play'
CATEGORY = 'status'
TAGS = 'start, run, media, video'
STATUS = 'approved'


def draw():
    inner = line(*triangle(11.9, 12, 11.34, 90), closed=True)      # softens the white inside the outlined triangle
    return Icon(circle(), hole(triangle(11.9, 12, 14.8, 90)), inner)
