"""Three quarters of a true circle, and the last quarter moved out."""
from softstone_icons.parts import *

LUCIDE = 'chart-pie'
CATEGORY = 'media'
TAGS = 'statistics, share, report, analytics'
STATUS = 'approved'
CURVE = 'a pie is cut out of a circle, its slices need one middle'


def draw():
    return Icon(
        body(wheel(10.6, 13.4, 9.6)),
        clear(box(11.6, 0, 25, 12.4, 0)),
        body([(13.6, 10.4, 1.2), arc(13.6, 10.4, 9.4, 270, 360)]),
    )
