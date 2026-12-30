"""Two arrows that rise from one line, heads as in move. All of it is 2.4 when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'arrows-up-from-line'
CATEGORY = 'arrows'
TAGS = 'this side up, package, upright, lift'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    parts = [line((2.5, 21.5), (21.5, 21.5))]
    for x in (6.4, 17.6):
        parts += arrow(270, x, 10.3, 16.2, 3.8, 1.4)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
