"""A round screen. A hand runs from the middle to the edge, through the gap of a ring."""
from softstone_icons.parts import *

LUCIDE = 'radar'
CATEGORY = 'media'
TAGS = 'scan, detect, sonar, monitoring, range'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(12, 12, 10.5)),
        line((17.4, 11.4), (17.4, 17.4, (6, 5.4)), (6.6, 17.4, 5.4), (6.6, 6.6, (5.4, 6)), (12.6, 6.6)),
        line((12, 12), (19, 5), hinge=(0, .3)),
        dot(12, 12, 2),
    )
