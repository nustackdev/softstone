"""The weights: Bold gets its numbers unchanged, the calculated ones lie between the two they come from."""
import pytest

from softstone_display import build
from softstone_display.measures import BLACK, BOLD, MEDIUM, REGULAR, SEMIBOLD, WEIGHTS, Ends

RULES = 'by_stem', 'by_bar', 'by_tight_bar', 'by_width', 'by_inner_corner'


def test_numbers_of_bold_stay():
    for number in (3.1, 16.4, 54, 75.6):
        assert BOLD.at(number, regular=1, black=99) == number
        assert [getattr(BOLD, rule)(number) for rule in RULES] == [number] * len(RULES)


def test_both_ends_get_their_own_value():
    assert [w.at(36, regular=30, black=41) for w in WEIGHTS] == pytest.approx([30, 32, 34, 36, 41])


@pytest.mark.parametrize('rule', RULES)
def test_weights_grow(rule):
    sizes = [getattr(w, rule)(10) for w in (REGULAR, MEDIUM, SEMIBOLD, BOLD, BLACK)]
    assert sizes == sorted(set(sizes))


def test_white_and_kerning_follow_the_weight():
    ends = Ends(6, regular=7, black=3)
    assert [w.share_of(.5, ends) for w in WEIGHTS] == pytest.approx([7, 20 / 3, 19 / 3, 6, 3])
    assert BLACK.share_of(.5, 6) == 3


def test_the_weights_are_one_family():
    """The same characters, heights and line in every weight, so that a line keeps its place when its weight changes."""
    fonts = [build.font(w) for w in WEIGHTS]
    for table, names in (('hhea', ('ascent', 'descent', 'lineGap')), ('OS/2', ('sxHeight', 'sCapHeight'))):
        for name in names:
            assert len({getattr(font[table], name) for font in fonts}) == 1, name
    assert len({tuple(font.getGlyphOrder()) for font in fonts}) == 1


def test_words_grow_with_the_weight():
    widths = [sum(build.draw(w)[c][1] for c in 'softstone') for w in WEIGHTS]
    assert widths == sorted(set(widths))
