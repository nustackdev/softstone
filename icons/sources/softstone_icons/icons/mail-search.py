"""A letter with the lens of `user-search` in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'mail-search'
CATEGORY = 'people'
TAGS = 'find email, look up, search inbox'
STATUS = 'approved'


def under(x, strip=2):
    """everything right of x and below the flap, but for a strip of the letter"""
    y = 12 + 1.03 * strip
    return clear([(x, 27, 0), (x, y - (x - 12) * .257, 1.5), (27, y - 3.85, 0), (27, 27, 0)])


def draw():
    x, y, r = 18.2, 18.2, 2.7
    edge = r * REACH / math.sqrt(2)
    return Icon(
        envelope(11), under(12.6),
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (22.5, 22.5), ink=True),
    )
