"""The cloud of cloud, with an arrow that comes down inside it."""
from softstone_icons.parts import *

LUCIDE = 'cloud-download'
CATEGORY = 'code'
TAGS = 'save, get, offline, import, storage'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    return Icon(
        body([arc(9.1, 11.8, 8.1, 90, 330), (16.9, 9.1, (1.4, .7)), arc(17.6, 14.5, 5.4, 270, 450)]),
        line((10.2, 8), (10.2, 15.2)), line((6.6, 12.2), (10.2, 15.8, 2.4), (13.8, 12.2)),
    )
