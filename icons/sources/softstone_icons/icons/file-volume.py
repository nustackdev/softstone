"""A page, and the speaker of volume-1 over its lower left corner. It is solid: it is too small for a white."""
from softstone_icons.parts import *

LUCIDE = 'file-volume'
CATEGORY = 'files'
TAGS = 'sound, audio, voice, recording'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6.5, 4.3))      # little of the page is left, so its bend is smaller
    speaker = dot(5, 17, ink=True)
    speaker.points = [(1.2, 15.6, 1), (3.5, 15.6, .6), (7.9, 12.4, 1.4), (7.9, 22.8, 1.4),
                      (3.5, 19.6, .6), (1.2, 19.6, 1)]
    return Icon(
        sheet, clear(box(-1, 11, 13.8, 27, 0, 7, 0, 0)), speaker,
        line((10.2, 14.6), (11.8, 17.6, 3), (10.2, 20.6), ink=True),
    )
