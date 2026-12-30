"""Three bows around one middle, on straight feet."""
from softstone_icons.parts import *

LUCIDE = 'rainbow'
CATEGORY = 'things'
TAGS = 'weather, colours, pride, arch, hope'
STATUS = 'approved'


def draw():
    bows = [[(12 - r, 18.8), (12 - r, 15.9 - r, r), (12 + r, 15.9 - r, r), (12 + r, 18.8)] for r in (9.8, 5.9, 2)]
    return Icon([line(*bow, heavy=2.4) for bow in bows], sign=True)
