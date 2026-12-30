"""The dot and the smallest wave of wifi. Nothing moves."""
from softstone_icons.parts import *

LUCIDE = 'wifi-low'
CATEGORY = 'code'
TAGS = 'wireless, network, weak signal, connection'
STATUS = 'approved'


def draw():
    return Icon(dot(12, 20.2, 1.9), line((7.6, 16.6), (12, 13.4, 5.4), (16.4, 16.6), heavy=2.4), sign=True)
