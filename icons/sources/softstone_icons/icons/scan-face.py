"""The corners of scan around two eyes and a mouth."""
from softstone_icons.parts import *

LUCIDE = 'scan-face'
CATEGORY = 'layout'
TAGS = 'face id, recognise, unlock, identity'
STATUS = 'approved'


def draw():
    mouth = line((7.8, 13.6), (12, 17.6, 5.6), (16.2, 13.6))
    return Icon(corners(3, 4, 3.4), dot(9, 9.2, 1.5), dot(15, 9.2, 1.5), mouth, sign=True)
