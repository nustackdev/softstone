"""Off: the left ring and the line below it go, the slash would leave crumbs of them."""
from softstone_icons.parts import *

LUCIDE = 'calendar-off'
CATEGORY = 'people'
TAGS = 'no date, unavailable, holiday, disabled'
STATUS = 'approved'


def draw():
    sheet = month()
    return Icon(sheet[0], line((10, 10), (22.5, 10)), sheet[4:], slash())
