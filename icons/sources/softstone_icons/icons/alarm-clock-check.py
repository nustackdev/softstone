"""The clock of `alarm-clock` with a check in place of its hands."""
from softstone_icons.parts import *

LUCIDE = 'alarm-clock-check'
CATEGORY = 'people'
TAGS = 'alarm set, reminder done, on time'
STATUS = 'approved'


def draw():
    return Icon(
        line((6, 19.4), (3.2, 22.2), ink=True), line((18, 19.4), (20.8, 22.2), ink=True),
        body(round_form(12, 13.4, 8.7)),
        line((2, 5.4), (5.4, 2), heavy=2.4), line((18.6, 2), (22, 5.4), heavy=2.4),
        check_mark(12, 13.4, 3.7),
    )
