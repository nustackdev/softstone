"""As the icon, with true round hooks."""
from softstone_icons.parts import *

LUCIDE = 'webhook'
CATEGORY = 'code'
TAGS = 'callback, event, integration, api, trigger'
STATUS = 'approved'
CURVE = 'a hook turns nearly all the way round its node'


def draw():
    side, y, r = 10.8, 16.8, 4.4
    x, middle = 12, y - side / math.tan(math.radians(60)) / 2
    left, right = x - side / 2, x + side / 2
    parts = []
    for k in range(3):
        hook = turn([(left, y)], 120 * k, x, middle)[0]
        arm = turn([(right, y), (left + 6.1, y, 1.9)], 120 * k, x, middle)
        parts += [line(*arm, arc(*hook, r, 42 + 120 * k, 195 + 120 * k), heavy=2.2)]
    return Icon(parts, [dot(*turn([(right, y)], 120 * k, x, middle)[0], 1.6) for k in range(3)], sign=True)
