"""The wide tile of layout-panel-top, and below it a broad tile and a narrow one."""
from softstone_icons.parts import *

LUCIDE = 'layout-template'
CATEGORY = 'layout'
TAGS = 'page, sections, wireframe, blocks'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 22.5, 10.5, 3, 3, 2, 2)),
        body(box(1.5, 13.5, 13, 22.5, 2, 2, 2, 3)),
        body(box(16, 13.5, 22.5, 22.5, 2, 2, 3.4, 2)),
    )
