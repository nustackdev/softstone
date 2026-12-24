"""A ring, open above, and a line in the gap."""
from nuglyph.parts import *

LUCIDE = 'power'
CATEGORY = 'code'
TAGS = 'on, off, switch, shutdown, start'
STATUS = 'approved'


def draw():
    return Icon(
        line(*round_form(12, 12.8, 9.4, 9.2), closed=True), clear([(12, 12), (19.6, 1), (4.4, 1)]),
        line((12, 1.4), (12, 11.2), heavy=3), sign=True,
    )
