"""A round face with two eyes and a mouth."""
from softstone_icons.parts import *

LUCIDE = 'smile'
CATEGORY = 'people'
TAGS = 'emoji, happy, face, reaction, mood'
STATUS = 'approved'


def draw():
    return Icon(circle(), dot(8.6, 9.6), dot(15.4, 9.6), line((7, 13.6), (12, 18.4, 6.8), (17, 13.6)))
