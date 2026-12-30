"""A strip with three holes on each side. When filled the picture is solid, the holes stay white inside the edge."""
from softstone_icons.parts import *

LUCIDE = 'film'
CATEGORY = 'media'
TAGS = 'movie, video, cinema, strip'
STATUS = 'approved'


def draw():
    side = 4.5, 19.5
    return Icon(
        body(box(1.5, 1.5, 22.5, 22.5, FIRM)),
        [line((x, 2.5), (x, 21.5), ink=True) for x in (6.5, 17.5)],
        [line((x - 2, y), (x + 2, y), ink=True) for x in side for y in (8.2, 15.8)],
        [seam((x, top), (x, low), longer=0) for x in side for top, low in ((3.5, 7.2), (9.2, 14.8), (16.8, 20.5))],
    )
