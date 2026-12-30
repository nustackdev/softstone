"""A dome that flows into its rim, with a clapper below."""
from nuglyph.parts import *

LUCIDE = 'bell'
CATEGORY = 'people'
TAGS = 'notification, alert, reminder, updates'
STATUS = 'approved'


def draw():
    return Icon(bell())
