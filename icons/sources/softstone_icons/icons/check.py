"""The bend sits low, the long arm leans."""
from softstone_icons.parts import *

LUCIDE = 'check'
CATEGORY = 'signs'
TAGS = 'done, yes, ok, confirm, accept'
STATUS = 'approved'


def draw():
    return Icon(line((3, 12.8), (9.4, 19, 3), (21, 5.9)), sign=True)
