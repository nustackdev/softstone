"""The dot of wifi alone. Nothing moves."""
from nuglyph.parts import *

LUCIDE = 'wifi-zero'
CATEGORY = 'code'
TAGS = 'wireless, network, no signal, connection'
STATUS = 'approved'


def draw():
    return Icon(dot(12, 20.2, 1.9), sign=True)
