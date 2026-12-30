"""A plain sheet and an arrow with two heads from its middle out over the upper right corner. When filled the corner is
clear, and inside the sheet the arrow goes on in white."""
from softstone_icons.parts import *

LUCIDE = 'scaling'
CATEGORY = 'arrows'
TAGS = 'resize, scale, enlarge, dimensions'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    inner = [(6.8, 12), (6.8, 17.2, 1.6), (12, 17.2)]
    outer = [(15.8, 2.5), (21.5, 2.5, 2), (21.5, 8.2)]
    return Icon(
        square(), clear(box(12.2, 0, 24, 11.8, 0, 0, 0, 2)),
        line((7.2, 16.8), (21.1, 2.9), ink=True, filled=[(14.4, 9.6), (20.7, 3.3)], heavy=2.4),
        line(*outer, ink=True, filled=move(outer, -.2, .2), heavy=2.4),
        line(*inner, ink=True, filled=[(19, 5), (20, 4)]),
        seam((7.4, 16.6), (13, 11), longer=0), seam(*inner, longer=0),
    )
