"""A page with an exclamation mark. As in lucide it has no fold: the mark needs the room."""
from softstone_icons.parts import *

LUCIDE = 'file-exclamation-point'
CATEGORY = 'files'
TAGS = 'warning, alert, error, important document'
STATUS = 'approved'


def draw():
    return Icon(page(fold=False), line((12, 7), (12, 14)), dot(12, 17.8))
