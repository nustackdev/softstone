"""The two links of link, pulled open, and a spark on each side of the break."""
from softstone_icons.parts import *

LUCIDE = 'unlink'
CATEGORY = 'writing'
TAGS = 'break link, remove url, disconnect, detach'
STATUS = 'approved'


def draw():
    half = [(3.2, 4.4), (10.7, 4.4, (6.4, 4.4)), (10.7, -4.4, (4.4, 5.6)), (3.2, -4.4)]
    half = turn(move(half, 12, 12), -45)
    spark = turn([(12, 2.6), (12, 7.8)], -45)
    return Icon(line(*half), line(*turn(half, 180)), line(*spark, heavy=2.4),
                line(*turn(spark, 180), heavy=2.4), sign=True)
