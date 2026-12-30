"""The handset of `phone` with two waves from its middle."""
from softstone_icons.parts import *

LUCIDE = 'phone-call'
CATEGORY = 'people'
TAGS = 'ringing, incoming call, dial, telephone'
STATUS = 'approved'


def draw():
    return Icon(
        body([
            (1.3, 1.3, 2.8), (8.2, 1.3, 2.4), (9.6, 8.2, 1.7), (6.9, 10.6, 1.3), (8.6, 15.4, 2.8), (13.4, 17.1, 1.3),
            (15.8, 14.4, 1.7), (22.7, 15.8, 2.4), (22.7, 22.7, 2.8), (1.3, 22.7, 16)]),
        line((12.3, 6.8), (17.2, 6.8, 4.5), (17.2, 11.7), heavy=2.4),
        line((12.3, 2.3), (21.7, 2.3, 8.9), (21.7, 11.7), heavy=2.4),
    )
