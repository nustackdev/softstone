"""One plain note, the head and the stem of music-2."""
from softstone_icons.parts import *

LUCIDE = 'music-3'
CATEGORY = 'media'
TAGS = 'song, note, audio, sound, tune'
STATUS = 'approved'


def draw():
    return Icon(body(round_form(11.2, 18.4, 5, 4.3)), line((15.2, 19), (15.2, 1.2), ink=True))
