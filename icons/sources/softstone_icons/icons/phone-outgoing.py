"""The handset of `phone`, and the arrow of `phone-incoming` turned round: it goes out."""
from softstone_icons.parts import *

LUCIDE = 'phone-outgoing'
CATEGORY = 'people'
TAGS = 'outgoing call, dial, calling, telephone'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        body([
            (1.3, 1.3, 2.8), (8.2, 1.3, 2.4), (9.6, 8.2, 1.7), (6.9, 10.6, 1.3), (8.6, 15.4, 2.8), (13.4, 17.1, 1.3),
            (15.8, 14.4, 1.7), (22.7, 15.8, 2.4), (22.7, 22.7, 2.8), (1.3, 22.7, 16)]),
        line((13, 11), (21.3, 2.7), heavy=2.4), line((15.1, 2.3), (21.7, 2.3, .8), (21.7, 8.9), heavy=2.4),
    )
