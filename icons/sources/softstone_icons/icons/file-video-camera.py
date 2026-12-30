"""A page, and the camera of video over its lower left corner. The lens is solid: it is too small for a white."""
from softstone_icons.parts import *

LUCIDE = 'file-video-camera'
CATEGORY = 'files'
TAGS = 'movie, film, clip, recording'
STATUS = 'approved'


def draw():
    sheet = page()
    sheet[0].points[3] = (21, 22.7, (6.5, 4.3))      # little of the page is left, so its bend is smaller
    lens = dot(12, 18, ink=True)
    lens.points = [(8.8, 17.4, .3), (13.6, 14.4, 1.2), (13.6, 21.9, 1.2), (8.8, 18.9, .3)]
    return Icon(sheet, clear(box(-1, 12.4, 15.3, 27, 0, 2, 0, 0)), body(box(1.2, 14, 9.8, 22.7, 2, 2, 2, 2.4)), lens)
