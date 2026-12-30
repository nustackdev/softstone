"""The first four bars of signal. Nothing moves."""
from softstone_icons.parts import *

LUCIDE = 'signal-high'
CATEGORY = 'code'
TAGS = 'good reception, strength, mobile, network, bars'
STATUS = 'approved'


def draw():
    return Icon([line((2.6 + 4.7 * k, 21.4), (2.6 + 4.7 * k, 17.4 - 3.7 * k)) for k in range(4)], sign=True)
