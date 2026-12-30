"""A page with a sun and a hill. The hill is solid in both states: a white inside it would be a crumb."""
from softstone_icons.parts import *

LUCIDE = 'file-image'
CATEGORY = 'files'
TAGS = 'picture, photo, graphic, document'
STATUS = 'approved'


def draw():
    hill = dot(12, 15.6)
    hill.points = [(6, 19.1, 1.8), (12.5, 11.4, 1.8), (17.2, 19.1, 1.8)]
    return Icon(page(), dot(8.2, 11.4, 1.6), hill)
