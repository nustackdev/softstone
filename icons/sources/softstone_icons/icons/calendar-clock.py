"""A calendar with a small clock in its lower right corner. The clock stays a ring when filled, so it lies on top."""
from softstone_icons.parts import *

LUCIDE = 'calendar-clock'
CATEGORY = 'people'
TAGS = 'schedule, appointment, later, deadline'
STATUS = 'approved'


def draw():
    return Icon(
        month(), clear(box(9, 9, 25, 25, 0)), line(*round_form(16.8, 16.8, 5.1), closed=True),
        line((16.5, 14.3), (16.5, 17.4, .9), (18.9, 18.6)),
    )
