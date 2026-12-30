"""The frame of `book` in dashes, laid out as in `square-dashed`: whole corners and a dash between them.
The line over the pages is whole: with it the frame stays a book at 16."""
from softstone_icons.parts import *

LUCIDE = 'book-dashed'
CATEGORY = 'writing'
TAGS = 'draft, missing book, placeholder, planned'
STATUS = 'approved'


def draw():
    gaps = [(x, y, x + 2.7, y + 5) for x in (7.5, 13.8) for y in (0, 19)] + [(0, 6, 24, 8.5), (0, 11.5, 24, 14)]
    return Icon(
        line((20.5, 21.5), (4.5, 21.5, 2.6), (4.5, 2.5, 3), (19.5, 2.5, 2.4), (19.5, 16.8, .5), (4.5, 16.8)),
        [clear(box(*gap, 0)) for gap in gaps],
        sign=True,
    )
