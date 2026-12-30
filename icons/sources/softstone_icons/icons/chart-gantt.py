"""The axes of the other charts and three bars, each starts later."""
from softstone_icons.parts import *

LUCIDE = 'chart-gantt'
CATEGORY = 'media'
TAGS = 'timeline, plan, schedule, project'
STATUS = 'approved'


def draw():
    bars = [line((l, y), (r, y)) for y, l, r in ((5, 7.5, 14), (10.7, 10.5, 18.5), (16.4, 15, 22))]
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), bars, sign=True)
