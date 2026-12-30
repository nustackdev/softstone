"""The box of package, a little to the right, and the lens of file-search over its left side. Under the lid the wall
stays as far down as the lens allows."""
from softstone_icons.parts import *

LUCIDE = 'package-search'
CATEGORY = 'code'
TAGS = 'find, track, look up, parcel, library'
STATUS = 'approved'
ALLOWED = {'silhouette': 'the side is cut along the front edge, which is ink when outlined, white when filled'}


def draw():
    x, y, r = 4.9, 17.5, 2.9
    edge = r * REACH / math.sqrt(2)
    cube = blunt([(12, .4, 3.4), (22, 6, 2.6), (22, 18, 2.6), (12, 23.8, 0), (2, 18, 2.6), (2, 6, 2.6)], 3, 2, 2.6)
    return Icon(
        body(move(cube, 1, 0)),
        line((3.6, 6.6), (13, 11.9, 2), (22.4, 6.6)),
        line((13, 11.5), (13, 22.4)),
        line((8.4, 3.3), (18, 8.7)),
        clear([(-1, 12), (7, 12), (12, 14.82), (12, 27), (-1, 27)]),       # the wall stays as high as the lens allows
        line(*round_form(x, y, r), closed=True, ink=True), line((x + edge, y + edge), (x + 4.8, y + 4.8), ink=True),
    )
