"""A screen with two rows of words, long and short in turn."""
from softstone_icons.parts import *

LUCIDE = 'captions'
CATEGORY = 'media'
TAGS = 'subtitles, cc, closed captions, text, video'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM)),
        line((6, 11), (9, 11)), line((12, 11), (18, 11)), line((6, 15.5), (12, 15.5)), line((15, 15.5), (18, 15.5)),
    )
