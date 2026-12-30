"""A head on shoulders that run into the shield, as in lucide: it is too narrow for a bust that stands free.
When filled the bust is one white form and the edge stays whole."""
from softstone_icons.parts import *
from softstone_icons.pen import both, outline

LUCIDE = 'shield-user'
CATEGORY = 'status'
TAGS = 'admin, moderator, account security, privacy'
STATUS = 'approved'


SHIELD = mirror([(12, 23.4, 2.4), (3, 17.8, (8.2, 8.6)), (3, 4.6, 2), (7.6, 4.4, 3), (12, 1, 2.4)])


class White(seam):
    """a white form of the filled set only: the part of these points that lies inside the edge of the shield"""
    def form(self, w, longer=(0, 0), end=None):
        return both(outline(self.points), outline(grow(SHIELD, -LINE)))


def draw():
    return Icon(
        body(SHIELD),
        hole(round_form(12, 9.9, 3.3)),
        line((5.8, 18.5), (8.4, 15.9, 2.8), (15.6, 15.9, 2.8), (18.2, 18.5), ink=True),
        White((3, 19.9, 0), (8, 14.9, 3), (16, 14.9, 3), (21, 19.9, 0), (21, 24, 0), (3, 24, 0)),
    )
