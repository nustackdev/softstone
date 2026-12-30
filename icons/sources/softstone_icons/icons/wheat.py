"""An ear laid to the upper right: one grain at the tip, two pairs along the stalk."""
from softstone_icons.parts import *

LUCIDE = 'wheat'
CATEGORY = 'things'
TAGS = 'grain, gluten, bread, cereal, farm, harvest'
STATUS = 'approved'
ALLOWED = {'thick': 'two grains and the stalk meet in one node'}


def draw():
    grain = [(0, 0, .5), (-5.8, -4, (6.2, 5.8)), (-1, -9.4, .8), (4.2, -4.8, (5.8, 5.6))]
    parts = [line((2, 22), (17.4, 6.6), ink=True)]
    for x in (5.8, 12.9):
        up = [(x + a, 24 - x + b, r) for a, b, r in grain]
        parts += [body(up), body([(24 - b, 24 - a, r) for a, b, r in up[::-1]])]
    return Icon(parts, body([(16.8, 7.2, .5), (16.4, 1, (5.8, 5.4)), (22.9, 1.1, .8), (23, 7.6, (5.4, 5.8))]))
