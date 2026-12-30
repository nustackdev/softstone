"""Six arms, each ends in a fork. A third branch between the two would clot at 16."""
from softstone_icons.parts import *

LUCIDE = 'snowflake'
CATEGORY = 'things'
TAGS = 'winter, cold, frost, freeze'
STATUS = 'approved'
ALLOWED = {'thick': 'three lines cross in one point'}


def draw():
    return Icon(
        [line(*turn([(12, 5.2), (12, 18.8)], 60 * k), heavy=2.4) for k in range(3)],
        [line(*turn([(8.8, 1.8), (12, 5.6), (15.2, 1.8)], 60 * k), heavy=2.4) for k in range(6)],
        sign=True,
    )
