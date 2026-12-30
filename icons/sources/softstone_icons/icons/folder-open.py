"""The front leaf lies on the back one."""
from softstone_icons.parts import *

LUCIDE = 'folder-open'
CATEGORY = 'files'
TAGS = 'directory, open project, browse'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 3, FIRM), (9.4, 3, 1.6), (12.6, 6, 1.6), (21, 6, FIRM), (21, 21, FIRM), (1.5, 21, FIRM)]),
        clear(box(0, 13, 8, 24, 0)),
        clear(box(18.4, 5, 24, 24, 0)),
        over(body([(6.2, 10.2, 2.9), (23, 10.2, 2.6), (20, 21, 4.4), (1.6, 21, 2.4)])),
    )
