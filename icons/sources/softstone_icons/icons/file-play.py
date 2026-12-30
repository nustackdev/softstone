"""A page with a play sign."""
from softstone_icons.parts import *

LUCIDE = 'file-play'
CATEGORY = 'files'
TAGS = 'video, movie, demo, document'
STATUS = 'approved'


def draw():
    return Icon(page(), hole(triangle(10.62, 14.8, 10.8, 90)))
