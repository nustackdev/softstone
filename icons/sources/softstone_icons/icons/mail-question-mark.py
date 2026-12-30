"""A letter with the question mark of `file-question-mark` in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'mail-question-mark'
CATEGORY = 'people'
TAGS = 'unknown sender, help, support, unsure'
STATUS = 'approved'
ALLOWED = {'silhouette': 'under the flap a strip of the filled letter would be a sliver beside the question mark'}


def under(x):
    """everything right of x and below the flap: what is left there would be a sliver"""
    y = 12.0
    return clear([(x, 27, 0), (x, y - (x - 12) * .257, 1.5), (27, y - 3.85, 0), (27, 27, 0)])


def draw():
    return Icon(
        envelope(11), under(13.8),
        line((16.4, 13.5), (21.8, 13.5, 2.6), (21.8, 16.6, 1.8), (19, 17.5, 1.1), (19, 18.8), ink=True),
        dot(19, 21.7, ink=True),
    )
