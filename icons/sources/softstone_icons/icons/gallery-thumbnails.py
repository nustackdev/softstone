"""A picture, and a row of four small ones below it, 3 wide and 3 apart."""
from softstone_icons.parts import *

LUCIDE = 'gallery-thumbnails'
CATEGORY = 'layout'
TAGS = 'carousel, slides, preview, filmstrip'
STATUS = 'approved'


def draw():
    row = [line((x, 21.5), (x + 3, 21.5), filled=((x, 21.1), (x + 3, 21.1)), heavy=2.8) for x in (1.5, 7.5, 13.5, 19.5)]
    return Icon(body(box(1.5, 1.5, 22.5, 18, FIRM, FIRM, 6, FIRM)), row)
