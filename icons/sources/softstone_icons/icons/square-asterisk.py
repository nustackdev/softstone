"""Three lines that cross in one point, in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-asterisk'
CATEGORY = 'status'
TAGS = 'required, wildcard, password, any'
STATUS = 'approved'
ALLOWED = {'thick': 'three lines cross in one point'}


def draw():
    return Icon(square(), [line(*turn([(12, 7), (12, 17)], k * 60)) for k in range(3)])
