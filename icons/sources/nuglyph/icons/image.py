"""A sheet with a sun and a hill; both ends of the hill meet a straight edge."""
from nuglyph.parts import *

LUCIDE = 'image'
CATEGORY = 'media'
TAGS = 'picture, photo, gallery'
STATUS = 'approved'


def draw():
    return Icon(square(), dot(7.9, 8, 2), line((7, 21), (15.2, 9.8, 1.8), (21, 13)))
