"""Badge; the clapper is only a dash here, a loop would be cut in half."""
from nuglyph.parts import *

LUCIDE = 'bell-minus'
CATEGORY = 'people'
TAGS = 'fewer notifications, unsubscribe'
STATUS = 'draft'


def draw():
    return Icon(bell(clapper=False), line((7.4, 21.4), (10.8, 21.4)), badge('minus', top=10.6))
