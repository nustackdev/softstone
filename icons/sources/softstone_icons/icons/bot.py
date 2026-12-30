"""A head with two eyes and ears, and a bent antenna."""
from softstone_icons.parts import *

LUCIDE = 'bot'
CATEGORY = 'code'
TAGS = 'robot, agent, assistant, ai'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3.5, 7.5, 20.5, 21, FIRM, FIRM, 5.4, 5.4)),
        line((12, 8.5), (12, 3.2, 2), (7.6, 3.2), ink=True),
        line((1.2, 13.8), (4.5, 13.8), ink=True),
        line((19.5, 13.8), (22.8, 13.8), ink=True),
        line((9, 12.2), (9, 15.6)),
        line((15, 12.2), (15, 15.6)),
    )
