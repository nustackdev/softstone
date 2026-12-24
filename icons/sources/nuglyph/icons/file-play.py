"""A page with a play sign."""
from nuglyph.parts import *

LUCIDE = 'file-play'
CATEGORY = 'files'
TAGS = 'video, movie, demo, document'
STATUS = 'approved'


def draw():
    return Icon(page(), hole([(7.6, 9.9, 2.2), (17.2, 14.8, 2.4), (7.6, 19.7, 2.2)]))
