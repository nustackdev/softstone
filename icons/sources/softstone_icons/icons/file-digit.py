"""A page, and a 0 and a 1 of binary over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-digit'
CATEGORY = 'files'
TAGS = 'number, binary, data, count'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6.5, 4.3))      # little of the page is left, so its bend is smaller
    return Icon(
        sheet, clear(box(-1, 12.4, 15.3, 27, 0, 2, 0, 0)),
        line(*round_form(4.5, 18.4, 2.4, 3.4), closed=True, ink=True),
        line((12.7, 14), (12.7, 22.8), ink=True), line((10, 17), (12.6, 15.5), ink=True),
    )
