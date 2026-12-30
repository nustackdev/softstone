"""The board of monitor with the cloud of cloud, about half as large."""
from softstone_icons.parts import *

LUCIDE = 'monitor-cloud'
CATEGORY = 'media'
TAGS = 'screen, desktop, remote, virtual, online'
STATUS = 'approved'
CURVE = 'lobes are round, one bend of ours has to become eight for them'


def draw():
    small = dot(12, 10.25)        # solid when outlined: a white inside it would close at 16
    small.points = [arc(10.6, 10.2, 3.7, 90, 330), (14.2, 8.95, (.7, .35)), arc(14.6, 11.4, 2.5, 270, 450)]
    return Icon(body(box(1.5, 3, 22.5, 17.5, FIRM)), small,
                line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)))
