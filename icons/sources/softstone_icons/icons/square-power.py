"""The sign of `power` in a plain sheet: a ring, open above, and a line in the gap."""
from softstone_icons.parts import *
from softstone_icons.pen import cut, outline

LUCIDE = 'square-power'
CATEGORY = 'status'
TAGS = 'on, off, switch, shutdown'
STATUS = 'approved'


class OpenRing(line):
    """a ring with a gap above"""

    def form(self, w, longer=(0, 0), end=None):
        return cut(super().form(w), outline(box(9, 5, 15, 12, 0)))


def draw():
    return Icon(square(), OpenRing(*round_form(12, 12.6, 4.9), closed=True), line((12, 5.8), (12, 11.6)))
