"""A sheet with a sun and a hill; both ends of the hill meet a straight edge."""
from softstone_icons.parts import *

LUCIDE = 'image'
CATEGORY = 'media'
TAGS = 'picture, photo, gallery'
STATUS = 'approved'


def draw():
    return Icon(square(), dot(7.6, 7.7, 2), line((9, 21.5), (16, 10.2, 1.8), (21.5, 13.1)))
