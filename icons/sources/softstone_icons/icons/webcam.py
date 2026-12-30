"""A round eye on a foot. The iris stays a ring when filled."""
from softstone_icons.parts import *

LUCIDE = 'webcam'
CATEGORY = 'media'
TAGS = 'camera, video, call, stream'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(12, 9.6, 8.6)),
        line(*round_form(12, 9.6, 3), closed=True),
        line((12, 17.2), (12, 21.8), ink=True),
        line((6.5, 21.8), (17.5, 21.8)),
    )
