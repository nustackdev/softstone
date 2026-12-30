"""The corners of a frame around a small lens. The lens stays thin when filled, so its white stays open."""
from softstone_icons.parts import *

LUCIDE = 'scan-search'
CATEGORY = 'layout'
TAGS = 'find in picture, inspect, detect, focus'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 4, 3.4), lens(10.8, 3.9, 16.7, heavy=LINE), sign=True)
