"""A sheet on two rings with a person in it, the one of `circle-user`."""
from softstone_icons.parts import *
from softstone_icons.pen import outline

LUCIDE = 'contact'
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
        hole(round_form(12, 10.9, 3.6, 3.75)),
        line((7.6, 21.5), (7.6, 17.3, 2.4), (16.4, 17.3, 2.4), (16.4, 21.5),
             filled=((7.6, 19.4), (7.6, 17.3, 2), (16.4, 17.3, 2), (16.4, 19.4))),
        White(*box(6.6, 16.3, 17.4, 20.2, 3, 3, .8, .8)),
    )
