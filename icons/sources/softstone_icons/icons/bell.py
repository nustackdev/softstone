"""A dome that flows into its rim, with a clapper below."""
from softstone_icons.parts import *

LUCIDE = 'bell'
CATEGORY = 'people'
TAGS = 'notification, alert, reminder, updates'
STATUS = 'approved'


def draw():
    return Icon(bell())
