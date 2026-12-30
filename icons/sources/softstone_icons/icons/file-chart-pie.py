"""A page, and the pie of chart-pie over its lower left corner. Its slice is solid in both states."""
from softstone_icons.parts import *

LUCIDE = 'file-chart-pie'
CATEGORY = 'files'
TAGS = 'report, statistics, share, analytics'
STATUS = 'approved'
CURVE = 'a pie is cut out of a circle, its slices need one middle'


def draw():
    x, y, r = 6.1, 17.8, 5
    slice_ = dot(x, y, ink=True)
    slice_.points = [(x + 1.8, y - 1.8, .8), arc(x + 1.8, y - 1.8, 4.2, 270, 360)]
    return Icon(
        page(), clear(box(-1, 10.3, 13.8, 27, 0, 7, 0, 0)), body(wheel(x, y, r)),
        clear(box(x + .2, y - 6, x + 6, y - .2, 0)),
        slice_,
    )
