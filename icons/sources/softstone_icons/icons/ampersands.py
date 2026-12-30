"""The sign of `ampersand` twice, narrow. Filled they are 2.3: thicker, the loops have no white left."""
from softstone_icons.parts import *

LUCIDE = 'ampersands'
CATEGORY = 'writing'
TAGS = 'and, logical and, operator, condition'
STATUS = 'approved'


def draw():
    sign = [(10.2, 19), (3.4, 8.9, 1), (3.4, 5, 2), (7.8, 5, 2), (7.8, 9.2, 1.3), (2.2, 12.4, 1.3), (2.2, 19, 2.3),
            (6.9, 19, 2.3), (9.9, 13.4)]
    return Icon(line(*sign, heavy=2.3), line(*move(sign, 11.7, 0), heavy=2.3), sign=True)
