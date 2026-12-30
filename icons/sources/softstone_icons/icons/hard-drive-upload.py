"""The low drive of hard-drive-download, and its arrow turned round: it leaves the drive."""
from softstone_icons.parts import *

LUCIDE = 'hard-drive-upload'
CATEGORY = 'code'
TAGS = 'send, disk, backup, store'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 13, 22.5, 22.5, 2.4, 2.4, 3.6, 3.6)),
        dot(13.4, 17.75, 1.2), dot(17.6, 17.75, 1.2),
        line((12, 10.8), (12, 2.7), heavy=2.4), line((7.4, 6.5), (12, 1.9, 2.4), (16.6, 6.5), heavy=2.4),
    )
