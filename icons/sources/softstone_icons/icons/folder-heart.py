"""A folder, and the small `heart` of message-circle-heart over its lower left corner."""
from softstone_icons.parts import *

LUCIDE = 'folder-heart'
CATEGORY = 'files'
TAGS = 'favourite folder, liked, loved'
STATUS = 'approved'


def draw():
    heart = mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])
    size = .5
    small = [(6.6 + (x - 12) * size, 17 + (y - 12.4) * size, tuple(size * b for b in bend) if isinstance(bend, tuple)
              else size * bend) for x, y, bend in heart]
    return Icon(folder(seams=False), clear(box(-1, 9.7, 13.9, 27, 0, 4, 0, 0)), body(small))
