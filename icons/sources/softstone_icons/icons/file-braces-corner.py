"""A page, and the two braces of braces over its lower left corner, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'file-braces-corner'
CATEGORY = 'files'
TAGS = 'json, object, curly brackets, code'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6.5, 4.3))      # little of the page is left, so its bend is smaller
    top, mid, low = 13.6, 17.7, 21.8
    half = [[(5.2, y), (3.6, y, 1.6), (3.6, mid, 1.6), (1.3, mid)] for y in (top, low)]
    other = [[(13 - p[0], *p[1:]) for p in points] for points in half]
    return Icon(sheet, clear(box(-1, 10.8, 13.2, 27, 0, 7, 0, 0)), [line(*points, ink=True) for points in half + other])
