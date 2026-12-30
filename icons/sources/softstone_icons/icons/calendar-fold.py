"""The calendar as a sheet whose lower right corner turns up, as in `sticky-note`."""
from softstone_icons.parts import *

LUCIDE = 'calendar-fold'
CATEGORY = 'people'
TAGS = 'page, sheet, date, month, schedule'
STATUS = 'approved'


def draw():
    rings = month()[2:]
    return Icon(
        body([(1.5, 3.5, FIRM), (22.5, 3.5, FIRM), (22.5, 15.9, 1.4), (15.9, 22.5, 1.4), (1.5, 22.5, FIRM)]),
        line((1.5, 10), (22.5, 10)), rings,
        line((22.5, 15.4), (15.4, 15.4, 2), (15.4, 22.5), hinge=(0, 2)),
    )
