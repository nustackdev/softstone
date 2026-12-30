"""A folder, and a key that stands over its lower left corner: the bow below, one tooth above, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'folder-key'
CATEGORY = 'files'
TAGS = 'access, private folder, secret, credentials'
STATUS = 'approved'


def draw():
    return Icon(
        folder(seams=False), clear(box(-1, 7.6, 10.4, 27, 0)),
        line(*round_form(4.9, 18.8, 2.7), closed=True, ink=True),
        line((4.9, 16.1), (4.9, 9.6), ink=True), line((4.9, 12.1), (8.8, 12.1), ink=True),
    )
