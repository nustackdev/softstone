"""The bell with a bent line on each side of its dome."""
from softstone_icons.parts import *

LUCIDE = 'bell-ring'
CATEGORY = 'people'
TAGS = 'alarm, ringing, notification, alert'
STATUS = 'approved'


def draw():
    wave = [(3.8, 2.3), (2.1, 4.8, 2.4), (2.1, 9.4)]
    return Icon(bell(), line(*wave, heavy=2.2), line(*[(24 - p[0], *p[1:]) for p in wave], heavy=2.2))
