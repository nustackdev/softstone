"""A page, and the key of key over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'file-key'
CATEGORY = 'files'
TAGS = 'password, access, secret, encrypted document'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6, 4))      # little of the page is left, so its bend is smaller
    return Icon(
        sheet, clear(box(-1, 13.9, 16.2, 27, 0, 2, 0, 0)),
        line(*round_form(4.4, 19.2, 2.3, 2.7), closed=True, ink=True),
        line((7, 19), (13.7, 19, 1.2), (13.7, 22.9), ink=True), line((10.2, 19), (10.2, 22.6), ink=True),
    )
