"""Five bars, each clearly higher than the one before."""
from softstone_icons.parts import *

LUCIDE = 'signal'
CATEGORY = 'code'
TAGS = 'strength, reception, mobile, network, bars'
STATUS = 'approved'


def draw():
    return Icon([line((2.6 + 4.7 * k, 21.4), (2.6 + 4.7 * k, 17.4 - 3.7 * k)) for k in range(5)], sign=True)
