"""A page, and the question mark of circle-question-mark over its lower left corner: under the ear it has no room."""
from softstone_icons.parts import *

LUCIDE = 'file-question-mark'
CATEGORY = 'files'
TAGS = 'unknown file, help, missing document'
STATUS = 'approved'


def draw():
    return Icon(
        page(), clear(box(-1, 9.8, 11.6, 27, 0, 6, 0, 0)),
        line((2, 13), (8.2, 13, 2.7), (8.2, 16, 1.8), (5.2, 16.9, 1.1), (5.2, 18.8), ink=True),
        dot(5.2, 21.7, ink=True),
    )
