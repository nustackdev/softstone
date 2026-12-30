"""The first three bars of signal. Nothing moves."""
from softstone_icons.parts import *

LUCIDE = 'signal-medium'
CATEGORY = 'code'
TAGS = 'fair reception, strength, mobile, network, bars'
STATUS = 'approved'


def draw():
    return Icon([line((2.6 + 4.7 * k, 21.4), (2.6 + 4.7 * k, 17.4 - 3.7 * k)) for k in range(3)], sign=True)
