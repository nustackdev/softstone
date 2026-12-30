"""A page with a dot and two waves."""
from softstone_icons.parts import *

LUCIDE = 'file-signal'
CATEGORY = 'files'
TAGS = 'sound, broadcast, wireless, audio document'
STATUS = 'approved'


def draw():
    return Icon(
        page(), dot(7.9, 15.6, 1.3), line((11, 13.4), (12.6, 15.6, 2.2), (11, 17.8)),
        line((14.6, 12.6), (17, 15.6, 3), (14.6, 18.6)),
    )
