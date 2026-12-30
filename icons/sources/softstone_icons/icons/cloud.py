"""Two round lobes on a flat bottom, with a step between them."""
from softstone_icons.parts import *

LUCIDE = 'cloud'
CATEGORY = 'code'
TAGS = 'online, storage, sync, weather'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    return Icon(body([
        arc(9.1, 12.1, 8.1, 90, 330), (16.9, 9.4, (1.4, .7)), arc(17.6, 14.8, 5.4, 270, 450),
    ]))
