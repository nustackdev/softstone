"""The face of `smile` with a straight mouth."""
from softstone_icons.parts import *

LUCIDE = 'meh'
CATEGORY = 'people'
TAGS = 'emoji, neutral, indifferent, face, reaction'
STATUS = 'approved'


def draw():
    return Icon(circle(), dot(8.6, 9.6), dot(15.4, 9.6), line((7, 15.4), (17, 15.4)))
