"""The first bar of signal alone. Nothing moves."""
from softstone_icons.parts import *

LUCIDE = 'signal-zero'
CATEGORY = 'code'
TAGS = 'no reception, strength, mobile, network, bars'
STATUS = 'approved'


def draw():
    return Icon(line((2.6, 21.4), (2.6, 17.4)), sign=True)
