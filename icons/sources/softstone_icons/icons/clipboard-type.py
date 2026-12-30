"""The board of clipboard with the T of `type` under the clip."""
from softstone_icons.parts import *

LUCIDE = 'clipboard-type'
CATEGORY = 'files'
TAGS = 'paste as text, plain text, font'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 3, 21, 22.7, 3, 3, 5.4, FIRM)),
        clear(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)), body(box(8.6, 1.3, 15.4, 7.1, 1.8, 1.8, 1.8, 1.8)),
        seam((7.6, -1), (7.6, 8.1, 2.4), (16.4, 8.1, 2.4), (16.4, -1), longer=0),
        line((7.8, 11.9), (16.2, 11.9)), line((12, 11.9), (12, 19)),
    )
