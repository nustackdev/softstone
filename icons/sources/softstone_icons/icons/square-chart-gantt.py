"""The three bars of `chart-gantt` in a plain sheet, each starts later."""
from softstone_icons.parts import *

LUCIDE = 'square-chart-gantt'
CATEGORY = 'status'
TAGS = 'timeline, plan, schedule, project'
STATUS = 'approved'


def draw():
    bars = [line((left, y), (right, y)) for y, left, right in ((7.4, 6.8, 12.4), (12, 9.2, 14.8), (16.6, 11.6, 17.2))]
    return Icon(square(), bars)
