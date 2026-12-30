"""A calendar in front, and the edge of one behind it, as in `folders`."""
from softstone_icons.parts import *

LUCIDE = 'calendars'
CATEGORY = 'people'
TAGS = 'dates, months, several, schedules'
STATUS = 'approved'


def draw():
    rings = [(line((x, 1.6), (x, 6), ink=True), seam((x, 4.3), (x, 5.9), longer=0)) for x in (10, 18)]
    return Icon(
        body(box(5.5, 3, 22.5, 18, 3.4, 3.4, 5.6, 3.4)), line((5.5, 8.6), (22.5, 8.6)), rings,
        line((2.5, 7.6), (2.5, 21, 5.6), (17, 21)),
    )
