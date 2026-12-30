"""The cloud of cloud-download with a line and a dot in it."""
from softstone_icons.parts import *

LUCIDE = 'cloud-alert'
CATEGORY = 'things'
TAGS = 'sync error, warning, storage problem'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    return Icon(
        body([arc(9.1, 11.8, 8.1, 90, 330), (16.9, 9.1, (1.4, .7)), arc(17.6, 14.5, 5.4, 270, 450)]),
        line((9.6, 7.3), (9.6, 11.6)), dot(9.6, 15),
    )
