"""The rope of lasso, open at the lower right for the cursor of square-mouse-pointer."""
from softstone_icons.parts import *

LUCIDE = 'lasso-select'
CATEGORY = 'layout'
TAGS = 'free select, cursor, area, crop'
STATUS = 'approved'


def draw():
    shape = [(10.7, 10.3, 1.8), (25, 16.1, 1.8), (18.7, 18.3, 1), (16.5, 24.6, 1.8)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    x, y = 6.4, 15.8
    return Icon(
        line(*round_form(12, 8.9, 9.8, 6.9), closed=True, heavy=2.6),
        line((x, y), (x, 19.6, 2.4), (9.5, 21.8), heavy=2.6),
        clear(box(13, 12, 27, 27, 0)), clear(box(9.2, 13.5, 27, 18, 0)),
        clear(round_form(x, y, 3.4)), line(*round_form(x, y, 2.4), closed=True, heavy=2.4),
        over(body(shape, white=white), gap=GAP),
    )
