"""A folder with a small lens as its mark. In `folder-search` the lens stands over the corner."""
from softstone_icons.parts import *

LUCIDE = 'folder-search-2'
CATEGORY = 'files'
TAGS = 'find in folder, look up, browse project'
STATUS = 'approved'


def draw():
    x, y, r = 10.2, 13, 2.6
    edge = r * REACH / math.sqrt(2)
    return Icon(folder(seams=False), line(*round_form(x, y, r), closed=True),
                line((x + edge, y + edge), (x + 4, y + 4)))
