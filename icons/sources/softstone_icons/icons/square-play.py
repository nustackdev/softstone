"""The play triangle in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-play'
CATEGORY = 'status'
TAGS = 'start, run, video, demo'
STATUS = 'approved'


def draw():
    inner = line(*triangle(11.9, 12, 11.34, 90), closed=True)      # softens the white inside the outlined triangle
    return Icon(square(), hole(triangle(11.9, 12, 14.8, 90)), inner)
