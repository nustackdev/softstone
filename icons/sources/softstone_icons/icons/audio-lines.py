"""Five lines, short at both ends. Each fills a column of pixels at 16, so the row stands half a pixel to the left."""
from softstone_icons.parts import *

LUCIDE = 'audio-lines'
CATEGORY = 'media'
TAGS = 'sound, voice, wave, recording'
STATUS = 'approved'


def draw():
    tall = 6, 14, 21, 11, 6
    places = 2.25, 6.75, 11.25, 15.75, 20.25
    return Icon([line((x, 12 - h / 2), (x, 12 + h / 2), heavy=2.5) for x, h in zip(places, tall)], sign=True)
