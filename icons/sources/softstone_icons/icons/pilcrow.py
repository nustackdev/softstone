"""One bowl and two stems. Filled the bowl is solid."""
from softstone_icons.parts import *

LUCIDE = 'pilcrow'
CATEGORY = 'writing'
TAGS = 'paragraph, text, formatting marks, hidden characters'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 3, (5.4, 5.6)), (13.2, 3, 0), (13.2, 14.2, 0), (3, 14.2, (5.6, 5.4))]),
        line((12.2, 4), (12.2, 21), ink=True, heavy=2.8), line((17.4, 4), (17.4, 21), ink=True, heavy=2.8),
        line((12, 4), (20.8, 4), ink=True),
    )
