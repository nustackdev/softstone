"""One note with a flag. Its head is as wide to its height as those of music."""
from softstone_icons.parts import *

LUCIDE = 'music-2'
CATEGORY = 'media'
TAGS = 'song, note, audio, sound, tune'
STATUS = 'approved'


def draw():
    return Icon(body(round_form(8.6, 18.4, 5, 4.3)), line((12.6, 19), (12.6, 2.4, 1.2), (19.6, 6.6), ink=True))
