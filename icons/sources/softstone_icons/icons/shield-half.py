"""A shield in two halves. When filled one half is solid and the other stays open: a white line through both points
would make it shorter."""
from softstone_icons.parts import *
from softstone_icons.pen import both, outline

LUCIDE = 'shield-half'
CATEGORY = 'status'
TAGS = 'security, partial, defence, contrast'
STATUS = 'approved'


SHIELD = mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])


class White(seam):
    """a white form of the filled set only: the part of these points that lies inside the edge of the shield"""
    def form(self, w, longer=(0, 0), end=None):
        return both(outline(self.points), outline(grow(SHIELD, -LINE)))


def draw():
    return Icon(
        body(SHIELD),
        line((12, 2), (12, 22), ink=True),
        White(*box(13, 0, 24, 24, 0)),
    )
