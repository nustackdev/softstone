"""The axes of the other charts and two candles at different heights. Their wicks stay thin when filled."""
from softstone_icons.parts import *

LUCIDE = 'chart-candlestick'
CATEGORY = 'media'
TAGS = 'stocks, trading, finance, market, graph'
STATUS = 'approved'


def draw():
    wicks = ((9.4, 4.6), (9.4, 8.4)), ((9.4, 13.6), (9.4, 18)), ((18, 1.4), (18, 5)), ((18, 11.4), (18, 16))
    return Icon(
        line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)),
        [line(a, b, ink=True, heavy=2) for a, b in wicks],
        body(box(6.4, 7.4, 12.4, 14.6, 1.6)), body(box(15, 4, 21, 12.4, 1.6)),
        sign=True,
    )
