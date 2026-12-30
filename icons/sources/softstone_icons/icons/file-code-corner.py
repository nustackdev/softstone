"""A page, and two angle brackets over its lower left corner, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'file-code-corner'
CATEGORY = 'files'
TAGS = 'script, source, program'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6.5, 4.3))      # little of the page is left, so its bend is smaller
    return Icon(
        sheet, clear(box(-1, 11.6, 14.3, 27, 0, 8, 0, 0)),
        line((5.1, 13.8), (2, 17.8, 1.2), (5.1, 21.8), ink=True),
        line((8.9, 13.8), (12, 17.8, 1.2), (8.9, 21.8), ink=True),
    )
