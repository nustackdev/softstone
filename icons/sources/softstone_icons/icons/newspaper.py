"""A front page with a picture and two lines, and the page folded behind it. Filled, the fold hangs on at the foot."""
from softstone_icons.parts import *

LUCIDE = 'newspaper'
CATEGORY = 'writing'
TAGS = 'news, article, press, blog'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 8.5, 9.5, 22.5, 2.8, .3, .3, 2.6)),
        body(box(7.5, 1.5, 22.5, 22.5, FIRM, FIRM, 5, .3)),
        seam((6.5, 9.5), (6.5, 19.3), longer=(2, 0)),
        hole(box(11.2, 5.1, 18.8, 11, 1.4)),
        line((11.2, 13.8), (18.8, 13.8)),
        line((11.2, 17.5), (15.6, 17.5)),
    )
