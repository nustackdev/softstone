"""Three lines that cross in one point."""
from softstone_icons.parts import *

LUCIDE = 'asterisk'
CATEGORY = 'signs'
TAGS = 'required, wildcard, any, star'
STATUS = 'approved'
ALLOWED = {'thick': 'three lines cross in one point'}


def draw():
    return Icon([line(*turn([(12, 3.8), (12, 20.2)], k * 60)) for k in range(3)], sign=True)
