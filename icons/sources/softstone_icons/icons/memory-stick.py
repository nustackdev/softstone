"""A long board with three chips, on its contacts."""
from softstone_icons.parts import *

LUCIDE = 'memory-stick'
CATEGORY = 'code'
TAGS = 'ram, memory, module, dimm, hardware'
STATUS = 'approved'


def draw():
    return Icon(
        [line((x, 14.5), (x, 20.6), ink=True) for x in (4.5, 9.5, 14.5, 19.5)],
        body(box(1.5, 4, 22.5, 16.5, 3.2, 3.2, 2.4, 2.4)),
        [line((x, 8), (x, 12.5)) for x in (7, 12, 17)],
    )
