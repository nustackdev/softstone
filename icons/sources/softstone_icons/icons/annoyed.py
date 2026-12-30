"""The face of `meh` with its eyes half shut."""
from softstone_icons.parts import *

LUCIDE = 'annoyed'
CATEGORY = 'people'
TAGS = 'emoji, bored, unimpressed, face, reaction'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((6, 9.6), (10.2, 9.6)), line((13.8, 9.6), (18, 9.6)), line((7, 15.6), (17, 15.6)))
