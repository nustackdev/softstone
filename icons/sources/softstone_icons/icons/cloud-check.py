"""The cloud of cloud-download, with a check inside it."""
from softstone_icons.parts import *

LUCIDE = 'cloud-check'
CATEGORY = 'code'
TAGS = 'synced, saved, backed up, uploaded, done'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    return Icon(
        body([arc(9.1, 11.8, 8.1, 90, 330), (16.9, 9.1, (1.4, .7)), arc(17.6, 14.5, 5.4, 270, 450)]),
        check_mark(9.7, 12.7, 3.6),
    )
