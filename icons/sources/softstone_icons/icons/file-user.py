"""A page with a head and shoulders, as in circle-user. It has no fold: the head needs the room."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'file-user'
CATEGORY = 'files'
TAGS = 'profile, contact, resume, personal document'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    sheet = page(fold=False)
    sheet[0].points[3] = (21, 22.7, 5)      # smaller than BIG: the shoulder stands free of it
    return Icon(
        sheet, hole(round_form(12, 10.4, 3.2, 3.4)),
        line((7.8, 21.7), (7.8, 16.8, 2.4), (16.2, 16.8, 2.4), (16.2, 21.7),
             filled=((7.8, 18.9), (7.8, 16.8, 2), (16.2, 16.8, 2), (16.2, 18.9))),
        White(*box(6.8, 15.8, 17.2, 19.7, 3, 3, .8, .8)),
    )
