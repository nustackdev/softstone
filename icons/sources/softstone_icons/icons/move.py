"""A cross with a small head at each end. All of it is 2.4 when filled, or the heads clot."""
from softstone_icons.parts import *

LUCIDE = 'move'
CATEGORY = 'arrows'
TAGS = 'drag, position, pan, all directions'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    ends = (0, 16.8, 12), (90, 12, 16.8), (180, 7.2, 12), (270, 12, 7.2)
    parts = [arrow(turned, x, y, 10.6, 3.8, 1.4) for turned, x, y in ends]
    for part in sum(parts, []):
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
