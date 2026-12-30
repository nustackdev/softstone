"""A page, and the small frame of scan over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-scan'
CATEGORY = 'files'
TAGS = 'read document, recognise text, ocr, capture'
STATUS = 'approved'


def draw():
    size, x, y = 4.3, 6.4, 17.4
    corner = [(x - size, y - 1.5), (x - size, y - size, 1.7), (x - 1.5, y - size)]
    return Icon(
        page(), clear(box(-1, 10.5, 13.3, 27, 0, 4, 0, 0)),
        [line(*turn(corner, 90 * k, x, y), ink=True) for k in range(4)],
    )
