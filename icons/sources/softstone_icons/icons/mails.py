"""A letter in front of another one."""
from softstone_icons.parts import *

LUCIDE = 'mails'
CATEGORY = 'people'
TAGS = 'emails, letters, threads, newsletter'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5.5, 2.5, 22.5, 17.5, 3, 3, 5, 5)),
        line((5.5, 7), (14, 12, 2.6), (22.5, 7)),
        line((2.5, 7.6), (2.5, 20.5, 5.6), (17, 20.5)),
    )
