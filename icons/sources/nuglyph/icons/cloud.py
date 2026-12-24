"""An eight sided frame for the lobe, so its side is full; it turns down before the step."""
from nuglyph.parts import *

LUCIDE = 'cloud'
CATEGORY = 'code'
TAGS = 'online, storage, sync, weather'
STATUS = 'approved'


def draw():
    return Icon(body([
        (5.5, 20.3, (5.6, 2.9)), (1, 15.5, (2.9, 3.5)), (1, 8.6, (3.5, 2.8)),  # the large lobe
        (5.5, 3.7, (2.8, 3.3)), (12.1, 3.7, (3.3, 3)), (16.6, 8.4, (3, 1.8)),
        (16.9, 11, .8),  # the step
        (19.8, 10.4, (2.2, 2.3)), (23, 13.7, (2.3, 1.7)), (23, 17, (1.7, 2.3)), (19.8, 20.3, (2.3, 4.6)),  # the small
    ]))
