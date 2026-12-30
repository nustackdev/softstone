"""A large headphone in front of the lower left corner of a page, as in lucide. The cups are solid."""
from softstone_icons.parts import *

LUCIDE = 'file-headphone'
CATEGORY = 'files'
TAGS = 'audio, sound, music, podcast, document'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6.5, 4.3))      # little of the page is left, so its bend is smaller
    cups = [dot(3, 20, ink=True), dot(11.8, 20, ink=True)]
    cups[0].points = box(1.2, 17.4, 4.9, 22.8, .3, 1.5, 1.8, 1.8)
    cups[1].points = box(9.9, 17.4, 13.6, 22.8, 1.5, .3, 1.8, 1.8)
    return Icon(
        sheet, clear(box(-3, 10.4, 15.2, 26, 0, (7.8, 9.4), 0, 0)),
        line((2.2, 19.4), (2.2, 13, (6.4, 5.2)), (12.6, 13, (5.2, 6.4)), (12.6, 19.4), ink=True),
        cups,
    )
