"""The face of `smile` with its mouth wide open."""
from softstone_icons.parts import *

LUCIDE = 'laugh'
CATEGORY = 'people'
TAGS = 'emoji, happy, haha, face, reaction'
STATUS = 'approved'


def draw():
    mouth = dot(12, 15)     # solid in outlined, white in filled, like the eyes
    mouth.points = [(6.6, 12.8, 1), (17.4, 12.8, 1), (17.4, 18.7, (4.8, 5.4)), (6.6, 18.7, (5.4, 4.8))]
    return Icon(circle(), dot(8.6, 9.6), dot(15.4, 9.6), mouth)
