"""The two c of `creative-commons` on a flat board."""
from softstone_icons.parts import *

LUCIDE = 'closed-caption'
CATEGORY = 'status'
TAGS = 'cc, subtitles, video, accessibility, text'
STATUS = 'approved'


def draw():
    c = [(10.9, 9.2), (6.7, 9.2, (3.5, 2.8)), (6.7, 14.8, (2.8, 3.5)), (10.9, 14.8)]
    return Icon(body(box(1.5, 4.5, 22.5, 19.5, FIRM, FIRM, 5, FIRM)), line(*c), line(*move(c, 7.2, 0)))
