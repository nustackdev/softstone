"""The face of `smile` with its mouth turned down."""
from softstone_icons.parts import *

LUCIDE = 'frown'
CATEGORY = 'people'
TAGS = 'emoji, sad, unhappy, face, reaction'
STATUS = 'approved'


def draw():
    return Icon(circle(), dot(8.6, 9.6), dot(15.4, 9.6), line((7, 17.8), (12, 13, 6.8), (17, 17.8)))
