"""Two rows set in behind a bar, below a full one."""
from softstone_icons.parts import *

LUCIDE = 'text-quote'
CATEGORY = 'writing'
TAGS = 'blockquote, citation, cite, indent'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 5), (17.5, 5)), line((9, 12), (21.5, 12)), line((9, 19), (21.5, 19)),
        line((3.5, 11), (3.5, 20), filled=((3.9, 10.6), (3.9, 20.4))),
        sign=True,
    )
