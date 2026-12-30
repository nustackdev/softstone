"""A true ring and its handle."""
from softstone_icons.parts import *

LUCIDE = 'search'
CATEGORY = 'layout'
TAGS = 'find, look, magnifier'
STATUS = 'approved'


def draw():
    c, r = 10, 7.6
    edge = c + r * REACH / math.sqrt(2)
    return Icon(line(*round_form(c, c, r), closed=True), line((edge, edge), (21.7, 21.7)), sign=True)
