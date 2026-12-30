"""A square note whose lower right corner turns up."""
from softstone_icons.parts import *

LUCIDE = 'sticky-note'
CATEGORY = 'files'
TAGS = 'memo, reminder, post, annotation'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 14.3, 1.4), (14.3, 22.5, 1.4), (1.5, 22.5, FIRM)]),
        line((22.5, 13.8), (13.8, 13.8, 2.6), (13.8, 22.5), hinge=(0, 2)),
    )
