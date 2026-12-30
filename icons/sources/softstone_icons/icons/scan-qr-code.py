"""The corners of scan around one finder square and a few modules. The square
keeps its white middle when filled."""
from softstone_icons.parts import *

LUCIDE = 'scan-qr-code'
CATEGORY = 'layout'
TAGS = 'code, link, camera, matrix'
STATUS = 'approved'


def draw():
    return Icon(
        corners(3, 4, 3.4), line(*box(7, 7, 12, 12, 1.2), closed=True, heavy=LINE),
        line((17, 11.4), (17, 17, 1.6), (11.4, 17), heavy=2.4),
        dot(16.9, 7.4, 1.4), dot(7.4, 16.9, 1.4), sign=True,
    )
