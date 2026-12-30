"""Three rows of text, and a lens where the lower two end."""
from softstone_icons.parts import *

LUCIDE = 'text-search'
CATEGORY = 'writing'
TAGS = 'find in text, look up, search document'
STATUS = 'approved'


def draw():
    x, y, r = 15.6, 14.2, 3.9
    edge = r * REACH / math.sqrt(2)
    parts = [
        line((2.5, 5), (21.5, 5)), line((2.5, 12), (8.4, 12)), line((2.5, 19), (8.4, 19)),
        line(*round_form(x, y, r), closed=True), line((x + edge, y + edge), (21.8, 20.4)),
    ]
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
