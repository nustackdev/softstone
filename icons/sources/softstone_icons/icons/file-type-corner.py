"""A page, and the T of type over its lower left corner, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'file-type-corner'
CATEGORY = 'files'
TAGS = 'font, text, letter, typography'
STATUS = 'approved'


def draw():
    return Icon(
        page(), clear(box(-1, 11, 12.9, 27, 0, 2, 0, 0)),
        line((1.4, 13.6), (11.2, 13.6), ink=True), line((6.3, 13.6), (6.3, 22.7), ink=True),
    )
