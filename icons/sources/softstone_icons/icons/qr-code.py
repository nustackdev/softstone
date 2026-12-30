"""Three finder squares and a few modules, all on whole pixels at 16. Filled, the squares keep a white middle."""
from softstone_icons.parts import *

LUCIDE = 'qr-code'
CATEGORY = 'code'
TAGS = 'scan, barcode, link, matrix'
STATUS = 'approved'


def draw():
    finders = [
        [body(box(x, y, x + 9, y + 9, 2.6)), [seam((x + 3, y + low), (x + 6, y + low), longer=0) for low in (4, 5)]]
        for x, y in ((1.5, 1.5), (13.5, 1.5), (1.5, 13.5))
    ]
    return Icon(
        finders,
        line((14.5, 22.5), (14.5, 14.5, 1.6), (18, 14.5), filled=((15, 22.5), (15, 15, 1.8), (18, 15)), heavy=3),
        dot(21, 15, 1.5), dot(21, 21, 1.5),
    )
