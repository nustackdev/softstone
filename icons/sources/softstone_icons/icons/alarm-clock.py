"""A clock on two feet with a bell on each shoulder."""
from softstone_icons.parts import *

LUCIDE = 'alarm-clock'
CATEGORY = 'people'
TAGS = 'wake up, timer, reminder, time'
STATUS = 'approved'


def draw():
    return Icon(
        line((6, 19.4), (3.2, 22.2), ink=True), line((18, 19.4), (20.8, 22.2), ink=True),
        body(round_form(12, 13.4, 8.7)),
        line((2, 5.4), (5.4, 2), heavy=2.4), line((18.6, 2), (22, 5.4), heavy=2.4),
        line((12, 8.8), (12, 14, 1.3), (15.4, 15.8)),
    )
