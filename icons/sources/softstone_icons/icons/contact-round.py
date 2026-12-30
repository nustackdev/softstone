"""The sheet of `contact` with the round person of `circle-user-round`."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'contact-round'
CATEGORY = 'people'
TAGS = 'address book, person, profile, card'
STATUS = 'approved'


class White(seam):
    """a white form of the filled set only"""

    def form(self, w, longer=(0, 0), end=None):
        return outline(self.points)


def draw():
    return Icon(
        body(box(1.5, 3.5, 22.5, 22.5, FIRM, FIRM, 5, FIRM)),
        line((7, 1.4), (7, 4.5), ink=True), line((17, 1.4), (17, 4.5), ink=True),
        hole(round_form(12, 10.65, 3.55)),
        line((7.4, 21.5), (7.4, 17, (2.8, 4.6)), (16.6, 17, (4.6, 2.8)), (16.6, 21.5),
             filled=((7.4, 19.4), (7.4, 17, (2.2, 4.6)), (16.6, 17, (4.6, 2.2)), (16.6, 19.4))),
        White(*box(6.4, 16, 17.6, 20.2, (3.2, 5.6), (5.6, 3.2), .8, .8)),
    )
