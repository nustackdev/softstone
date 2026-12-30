"""The clock of `alarm-clock` with a plus in place of its hands."""
from softstone_icons.parts import *

LUCIDE = 'alarm-clock-plus'
CATEGORY = 'people'
TAGS = 'add alarm, new reminder, more time'
STATUS = 'approved'


def draw():
    return Icon(
        line((6, 19.4), (3.2, 22.2), ink=True), line((18, 19.4), (20.8, 22.2), ink=True),
        body(round_form(12, 13.4, 8.7)),
        line((2, 5.4), (5.4, 2), heavy=2.4), line((18.6, 2), (22, 5.4), heavy=2.4),
        plus_mark(12, 13.4, 3.6),
    )
