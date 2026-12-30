"""A drive seen from the front and a little from above, with two lights at the right of its face."""
from softstone_icons.parts import *

LUCIDE = 'hard-drive'
CATEGORY = 'code'
TAGS = 'disk, storage, hdd, volume, server'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.5, 20.5, 4.4), (1.5, 10, 1.8), (4.6, 4, 2)])),
        line((1.5, 10.5), (22.5, 10.5)),
        dot(13.4, 15.75, 1.3), dot(17.6, 15.75, 1.3),
    )
