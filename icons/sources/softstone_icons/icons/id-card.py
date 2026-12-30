"""A flat card with a small person and two lines. The bust is solid, an open one would close at 16."""
from softstone_icons.parts import *

LUCIDE = 'id-card'
CATEGORY = 'people'
TAGS = 'identity, badge, pass, profile, contact'
STATUS = 'approved'


class Bust(dot):
    """a small solid form that turns white in the body, like a dot"""

    def __init__(self, points):
        body.__init__(self, points)


def draw():
    return Icon(
        body(box(1.5, 4.5, 22.5, 19.5, FIRM, FIRM, 5, FIRM)),
        dot(8.7, 9.6, 1.6),
        Bust(box(5.5, 13, 11.9, 16, (2.2, 2.8), (2.8, 2.2), .7, .7)),
        line((14.8, 9.8), (18.8, 9.8)), line((14.8, 14.2), (18.8, 14.2)),
    )
