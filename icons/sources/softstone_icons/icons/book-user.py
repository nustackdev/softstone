"""The closed book with a head and shoulders on its cover, solid, as in `id-card`."""
from softstone_icons.parts import *

LUCIDE = 'book-user'
CATEGORY = 'writing'
TAGS = 'contacts, address book, biography, people'
STATUS = 'approved'


def draw():
    bust = dot(12, 13)
    bust.points = box(7.6, 11.5, 16.4, 14.3, (2.2, 3.2), (3.2, 2.2), .7, .7)
    return Icon(
        body(box(3.5, 1.5, 20.5, 22.5, 6, FIRM, 1.4, 6)),
        line((20.5, 17), (4.5, 17, 3), (4.5, 20), filled=((20.5, 17), (7, 17))),
        opening(box(17.6, 18, 23, 20.5, 0)),
        dot(12, 7.4, 2.3, 2.4), bust,
    )
