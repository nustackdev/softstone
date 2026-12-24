"""A sheet with a sun and a hill; both ends of the hill meet a straight edge."""
from nuglyph.parts import *

LUCIDE = 'image'
CATEGORY = 'media'
TAGS = 'picture, photo, gallery'
STATUS = 'approved'


def draw():
    return Icon(square(), dot(7.6, 7.7, 2), line((6.7, 21.5), (15.3, 9.7, 1.8), (21.5, 13)))
