"""An x between the two bends of parentheses. Filled, the x is lighter than they are, so its arms stay."""
from softstone_icons.parts import *

LUCIDE = 'variable'
CATEGORY = 'code'
TAGS = 'x, value, parameter, math, code'
STATUS = 'approved'


def draw():
    left = [(6.8, 1.9), (.8, 12, 11.4), (6.8, 22.1)]
    x = x_mark(12, 12, 3.4)
    for arm in x:
        arm.more['heavy'] = 2.2
    return Icon(line(*left), line(*turn(left, 180)), x, sign=True)
