"""Off: the megaphone, struck through. The lower part leans on the slash, the white runs along its upper side only.
The cuff goes, it would clot beside the slash."""
from softstone_icons.parts import *

LUCIDE = 'megaphone-off'
CATEGORY = 'things'
TAGS = 'no news, quiet, mute, no announcements'
STATUS = 'approved'


def draw():
    return Icon(
        body([(6, 13.1, .3), (11.7, 13.1, .3), (13.3, 22.7, 2.6), (7.2, 22.7, 2.6)]),
        body([(1.2, 6, 3), (12.6, 6, (2.4, 4)), (19.6, 1.6, 1.4), (22.8, 1.6, 1.6),
              (22.8, 19.4, 1.6), (19.6, 19.4, 1.4), (12.6, 15, (4, 2.4)), (1.2, 15, 3)]),
        opening([(11.8, 11.8), (18, 18), (12.5, 18), (12, 15)]),      # a stub between handle and slash
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]), clear([(15.6, 15.6), (30, 15.6), (30, 30)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
