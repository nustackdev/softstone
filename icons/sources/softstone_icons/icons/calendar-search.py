"""A calendar with a lens in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'calendar-search'
CATEGORY = 'people'
TAGS = 'find date, look up event, availability'
STATUS = 'approved'


def draw():
    x, y, r = 15.8, 15.8, 3.3
    edge = r * REACH / math.sqrt(2)
    return Icon(
        month(), clear(box(9.8, 9, 25, 25, 0)),
        line(*round_form(x, y, r), closed=True), line((x + edge, y + edge), (x + 6.6, y + 6.6)),
    )
