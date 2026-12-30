"""A letter with an exclamation mark in the clear corner. It is narrow, so more of the letter stays."""
from softstone_icons.parts import *

LUCIDE = 'mail-warning'
CATEGORY = 'people'
TAGS = 'alert, spam, problem, important'
STATUS = 'approved'


def under(x, strip=2):
    """everything right of x and below the flap, but for a strip of the letter"""
    y = 12 + 1.03 * strip
    return clear([(x, 27, 0), (x, y - (x - 12) * .257, 1.5), (27, y - 3.85, 0), (27, 27, 0)])


def draw():
    return Icon(
        envelope(11), under(16.3),
        line((19.9, 13.7), (19.9, 18.2), ink=True), dot(19.9, 21.6, ink=True),
    )
