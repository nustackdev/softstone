"""The stop square in a round body, firm at its corners. Its sides lie on whole pixels at 16."""
from nuglyph.parts import *

LUCIDE = 'circle-stop'
CATEGORY = 'status'
TAGS = 'halt, end, media, abort'
STATUS = 'approved'


def draw():
    return Icon(circle(), hole(box(7.5, 7.5, 16.5, 16.5, 1.2)))
