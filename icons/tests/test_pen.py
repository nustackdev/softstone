"""The pen: one curve, and both states from one drawing."""
import math

import pytest

from nuglyph import pen
from nuglyph.check import ours, shape
from nuglyph.icon import Icon, body, disc, dot, hole, line, opening, over, seam
from nuglyph.pen import HANDLE, LINE, SIGN, box, contours, outline, path_data, raw, round_form, soften


def ink(icon, filled):
    return shape(icon.draw(filled), [])


SQUARE = body(box(2, 2, 22, 22))


def test_the_curve_runs_through_the_middle_of_the_cubic_superellipse():
    bend = next(s for s in contours(outline(round_form(0, 0, 1)))[0] if len(s) == 4)
    x, y = (sum(k * p[i] for k, p in zip((1, 3, 3, 1), bend)) / 8 for i in (0, 1))
    assert abs(x) ** 3 + abs(y) ** 3 == pytest.approx(1, abs=1e-3)


def test_a_point_cannot_bring_a_handle_of_its_own():
    with pytest.raises(ValueError, match='one curve'):
        outline([(0, 0, 1, .55), (9, 0, 1), (9, 9, 1)])


def test_bends_that_do_not_fit_are_refused():
    with pytest.raises(ValueError, match='the edge is'):
        outline(box(2, 2, 8, 8, 5))


def test_every_bend_is_the_curve():
    pen.DRAWN.clear()
    Icon(SQUARE, line((8, 12), (16, 12)), line((12, 2), (12, 22))).draw(False)
    assert pen.DRAWN and all(ours(bend) for bend in pen.DRAWN)


def test_soften_leaves_no_raw_corner():
    sharp = outline(box(2, 2, 22, 22, 0))
    assert len(raw(contours(sharp)[0])) == 4
    assert all(raw(c) == [] for c in contours(soften(sharp)))


def test_a_line_keeps_its_width_through_a_bend():
    form = shape(pen.stroke([(2, 2), (20, 2, 8), (20, 20)], LINE), [])
    assert form.area == pytest.approx(LINE * 33, rel=.05)
    assert form.buffer(-LINE * .53).is_empty


def test_a_body_is_a_line_and_then_a_solid():
    assert ink(Icon(SQUARE), False).area == pytest.approx(4 * 18 * LINE, rel=.05)
    assert ink(Icon(SQUARE), True).area == pytest.approx(400, rel=.05)


def test_a_line_inside_a_body_turns_white():
    icon = Icon(SQUARE, line((8, 12), (16, 12)))
    assert ink(icon, False).covers(shape(outline(box(9, 11.5, 15, 12.5, 0)), []))
    assert not ink(icon, True).intersects(shape(outline(box(9, 11.5, 15, 12.5, 0)), []))


def test_a_line_that_reaches_the_edge_parts_the_body():
    across = [(2, 12), (22, 12)]
    assert len(getattr(ink(Icon(SQUARE, line(*across)), True), 'geoms', [0])) == 2
    assert ink(Icon(SQUARE, line(*across, hinge=(0, 3))), True).geom_type == 'Polygon'


def test_a_ring_keeps_its_middle_and_a_hole_does_not():
    ring = Icon(SQUARE, line(*round_form(12, 12, 4), closed=True))
    assert len(ink(ring, True).geoms) == 2
    assert ink(Icon(SQUARE, hole(round_form(12, 12, 5))), True).geom_type == 'Polygon'


def test_signs_are_heavier_when_filled():
    outlined, filled = (ink(Icon(line((3, 12), (21, 12)), sign=True), f).bounds for f in (False, True))
    assert outlined[3] - outlined[1] == pytest.approx(LINE, abs=.01)
    assert filled[3] - filled[1] == pytest.approx(SIGN, abs=.01)


def test_a_line_may_move_and_get_heavier_when_filled():
    icon = Icon(SQUARE, line((9, 3), (9, 21), filled=((8, 3), (8, 21))))
    plain = Icon(SQUARE, line((9, 3), (9, 21)))
    assert ink(icon, False).equals(ink(plain, False))
    assert sorted(round(part.bounds[0], 2) for part in ink(icon, True).geoms) == [2, 9]
    beside = Icon(SQUARE, line((23, 3), (23, 21), ink=True, heavy=SIGN))
    assert ink(beside, False).bounds[2] == pytest.approx(24, abs=.01)
    assert ink(beside, True).bounds[2] == pytest.approx(24.4, abs=.01)


def test_seam_is_for_filled_and_opening_for_outlined():
    plain = [ink(Icon(SQUARE), f).area for f in (False, True)]
    seamed = [ink(Icon(SQUARE, seam((2, 9), (22, 9))), f).area for f in (False, True)]
    opened = [ink(Icon(SQUARE, opening(box(8, 18, 16, 24, 0))), f).area for f in (False, True)]
    assert seamed[0] == plain[0] and seamed[1] < plain[1]
    assert opened[0] < plain[0] and opened[1] == plain[1]


def test_a_hollow_disc_gets_heavier_to_the_inside_only():
    outlined, filled = (ink(Icon(disc(12, 12, 10, hollow=True), sign=True), f) for f in (False, True))
    assert outlined.bounds == pytest.approx(filled.bounds, abs=.01)
    assert outlined.area == pytest.approx(math.pi * (10 ** 2 - (10 - LINE) ** 2), rel=.01)
    assert filled.area == pytest.approx(math.pi * (10 ** 2 - (10 - SIGN) ** 2), rel=.01)


def test_what_lies_on_top_keeps_white_around_it():
    icon = Icon(SQUARE, over(dot(22, 12, 3)))
    around = shape(outline(round_form(22, 12, 4.2)), []).difference(shape(outline(round_form(22, 12, 3.4)), []))
    assert not ink(icon, True).intersects(around)


def test_the_path_is_plain():
    data = path_data(Icon(SQUARE).draw(False))
    assert set(data) <= set('MLCZ0123456789.- ') and data.count('M') == data.count('Z') == 2


def test_round_forms_reach_as_far_as_the_pen_says():
    bend = contours(outline(round_form(0, 0, 1)))[0]
    far = max(math.dist((0, 0), [sum(k * p[i] for k, p in zip((1, 3, 3, 1), s)) / 8 for i in (0, 1)]) for s in bend)
    assert far == pytest.approx(pen.REACH, abs=1e-6)
    assert HANDLE == .7832
