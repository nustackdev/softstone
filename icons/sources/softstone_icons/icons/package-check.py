"""The box of package, with a check in the lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'package-check'
CATEGORY = 'code'
TAGS = 'delivered, received, verified, parcel, done'
STATUS = 'approved'
ALLOWED = {'silhouette': 'the corner is cut along the front edge, which is ink when outlined, white when filled'}


def draw():
    return Icon(
        body(blunt([(12, .4, 3.4), (22, 6, 2.6), (22, 18, 2.6), (12, 23.8, 0), (2, 18, 2.6), (2, 6, 2.6)], 3, 2, 2.6)),
        line((2.6, 6.6), (12, 11.9, 2), (21.4, 6.6)),
        line((12, 11.5), (12, 22.4)),
        line((7.4, 3.3), (17, 8.7)),
        clear(box(13, 13.4, 27, 27, 0)), seam((13.9, 10.4), (13.9, 14), longer=0),       # a flat end, not a splinter
        badge('check')[1:],
    )
