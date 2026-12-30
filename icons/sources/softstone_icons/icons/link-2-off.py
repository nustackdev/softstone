"""The two ends of `link-2`, struck through. The bar between them goes: the slash would leave two crumbs."""
from softstone_icons.parts import *

LUCIDE = 'link-2-off'
CATEGORY = 'writing'
TAGS = 'broken link, no url, disconnect, detach'
STATUS = 'approved'


def draw():
    half = [(9.9, 17), (2.4, 17, (6.4, 5)), (2.4, 7, (5, 6.4)), (9.9, 7)]
    return Icon(line(*half), line(*turn(half, 180)), clear(box(6, 5, 12, 9, 0)), clear(box(12, 15, 18, 19, 0)),
                over(line((2.6, 2.6), (21.4, 21.4), heavy=2.4), gap=1.8), sign=True)
