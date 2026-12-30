"""The cloud of cloud-download, with an arrow that goes up inside it."""
from softstone_icons.parts import *

LUCIDE = 'cloud-upload'
CATEGORY = 'code'
TAGS = 'send, sync, backup, storage, publish'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    return Icon(
        body([arc(9.1, 11.8, 8.1, 90, 330), (16.9, 9.1, (1.4, .7)), arc(17.6, 14.5, 5.4, 270, 450)]),
        line((10.2, 9), (10.2, 16)), line((6.8, 11.8), (10.2, 8.4, 2.4), (13.6, 11.8)),
    )
