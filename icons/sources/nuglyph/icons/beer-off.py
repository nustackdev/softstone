"""Off: the mug under its foam. The lower arm of the handle and the left of the wave go, the slash would hit them."""
from nuglyph.parts import *

LUCIDE = 'beer-off'
CATEGORY = 'life'
TAGS = 'no alcohol, sober, dry, bar, pub'
STATUS = 'draft'


def draw():
    return Icon(
        body([(2.6, 1.2, (8, 6.6)), (17.4, 1.2, (6.6, 8)), (17.4, 22.6, 4.4), (2.6, 22.6, 4.4)]),
        line((16.4, 12.8), (21.4, 12.8, 3), (21.4, 16.4), ink=True),
        line((9, 9.2), (13.7, 6.2, 1.8), (17.4, 8.2)),
        slash(),
    )
