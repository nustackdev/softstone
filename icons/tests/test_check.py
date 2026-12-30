"""The check finds what it should: for every rule a drawing that breaks it."""
import math

import pytest

from softstone_icons import check, library
from softstone_icons.icon import Icon, body, clear, disc, dot, line, opening
from softstone_icons.library import Entry
from softstone_icons.parts import circle
from softstone_icons.pen import arc, box, ellipse, wheel

GOOD = {'lucide': 'x', 'category': 'signs', 'tags': ['one', 'two'], 'status': 'draft'}
WRONG = {
    'box': Icon(body(box(0, 0, 24, 24))),
    'thin': Icon(body(box(2, 2, 22, 22), white=box(3, 3, 21, 21, 1))),
    'thick': Icon(body(box(2, 2, 22, 22), white=box(6, 6, 18, 18, 1))),
    'white': Icon(body(box(2, 2, 11.5, 22)), body(box(12.5, 2, 22, 22))),
    'crumb': Icon(circle(), line((12, 12), (12.8, 12))),
    'silhouette': Icon(body(box(2, 2, 22, 22)), opening(box(0, 0, 24, 14, 0))),
    'draws': Icon(body(box(2, 2, 22, 22, 14))),
}


def rules(monkeypatch, icon, **about):
    monkeypatch.setattr(check, 'load', lambda name: Entry(name, icon, **GOOD | about))
    return {rule for _, rule, _ in check.faults('made-up')}


def test_a_good_icon_passes(monkeypatch):
    assert rules(monkeypatch, Icon(circle(), dot(12, 12, 1.5))) == set()


@pytest.mark.parametrize('rule', WRONG)
def test_finds(monkeypatch, rule):
    assert rule in rules(monkeypatch, WRONG[rule])


@pytest.mark.parametrize('about', [
    {'lucide': ''}, {'category': 'animals'}, {'tags': ['one']}, {'tags': ['one', 'one']}, {'status': 'done'},
    {'allowed': {'thick': ''}}, {'allowed': {'ugly': 'why not'}}])
def test_finds_missing_words(monkeypatch, about):
    assert rules(monkeypatch, Icon(circle()), **about) == {'about'}


def test_an_exception_needs_a_reason_and_then_holds(monkeypatch):
    assert 'thick' not in rules(monkeypatch, WRONG['thick'], allowed={'thick': 'a test'})


def test_a_line_may_be_thin_on_purpose_but_not_by_accident(monkeypatch):
    def sign(*parts):
        return rules(monkeypatch, Icon(line((3, 6), (21, 6)), *parts, sign=True))
    assert sign(line((3, 14), (21, 14), heavy=2)) == set()
    assert 'thin' in sign(line((3, 14), (21, 14), heavy=1.4))
    half = box(0, 14.2, 24, 24, 0)      # cuts the line along its length
    assert 'thin' in sign(line((3, 14), (21, 14)), clear(half))
    assert 'thin' in sign(line((3, 14), (21, 14), heavy=2), clear(half))
    # one line that is thin on purpose excuses no other
    assert 'thin' in sign(line((3, 12), (21, 12), heavy=2), line((3, 18), (21, 18)), clear(box(0, 18.2, 24, 24, 0)))


def test_a_tip_may_not_come_near_an_edge(monkeypatch):
    def arrow(far):     # it points at a bar; both grow when filled, so there is less white
        return rules(monkeypatch, Icon(
            line((6, 6), (12, 12, 1), (6, 18)), line((12 + far, 3), (12 + far, 21)), sign=True))
    assert arrow(5) == set()
    assert arrow(3.6) == {'white'}


def broken(points, bends=False):
    """a path that did not come from the pen"""
    import pathops
    path = pathops.Path()
    pen = path.getPen()
    pen.moveTo(points[0])
    pen.curveTo(*points[1:]) if bends else [pen.lineTo(p) for p in points[1:]]
    pen.closePath()
    return path


class Foreign:
    """an icon with a path of its own"""
    sign, parts = False, []

    def __init__(self, path):
        self.path = path

    def draw(self, filled):
        return self.path


def test_finds_a_raw_corner_and_an_outline_that_crosses_itself(monkeypatch):
    assert 'corner' in rules(monkeypatch, Foreign(broken([(2, 2), (22, 2), (22, 22), (2, 22)])))
    assert 'outline' in rules(monkeypatch, Foreign(broken([(2, 2), (20, 20), (20, 2), (2, 20)])))


def test_finds_another_curve(monkeypatch):
    circular = broken([(2, 12), (2, 6.48), (6.48, 2), (12, 2)], bends=True)
    assert 'curve' in rules(monkeypatch, Foreign(circular))


WHY = 'the arrow turns, a squircle stops it'


def named(monkeypatch, name, icon, **about):
    monkeypatch.setattr(check, 'load', lambda name: Entry(name, icon, **GOOD | about))
    return {rule for _, rule, _ in check.faults(name)}


@pytest.mark.parametrize('icon', [
    Icon(disc(12, 12, 10)), Icon(body(wheel(12, 12, 10))), Icon(line(*ellipse(12, 12, 9, 6, 30), closed=True)),
    Icon(line((3, 14), arc(12, 14, 6, 180, 360), (21, 14)))])
def test_a_true_arc_is_free_but_needs_a_reason(monkeypatch, icon):
    for name in ('made-up', 'moon', 'variants/moon-2'):
        assert named(monkeypatch, name, icon) == {'reason'}
        assert named(monkeypatch, name, icon, allowed={'reason': 'this has a line of its own'}) == {'reason'}
        assert named(monkeypatch, name, icon, curve=WHY) == set()


@pytest.mark.parametrize('curve', ['', ' ', 'round', 'two lines\nof reason', None, True, 3])
def test_a_reason_is_one_line_of_words(monkeypatch, curve):
    assert named(monkeypatch, 'made-up', Icon(body(wheel(12, 12, 10))), curve=curve) == {'reason'}


def test_our_curve_needs_no_reason(monkeypatch):
    assert named(monkeypatch, 'made-up', Icon(circle())) == set()


def test_a_reason_opens_nothing_else(monkeypatch):
    circular = broken([(2, 12), (2, 6.48), (6.48, 2), (12, 2)], bends=True)
    assert 'curve' in named(monkeypatch, 'made-up', Foreign(circular), curve=WHY)


def rim(r, sides):
    """a wheel of many short bends"""
    far, half = r / math.cos(math.pi / sides), r * math.tan(math.pi / sides) * .98
    return [(12 + far * math.cos(a), 12 + far * math.sin(a), half)
            for a in (2 * math.pi / sides * (k + .5) for k in range(sides))]


@pytest.mark.parametrize('sides', [10, 20, 36])
def test_an_imitation_of_a_circle_is_found(monkeypatch, sides):
    fake = Icon(body(rim(10, sides)))
    assert named(monkeypatch, 'made-up', fake) == {'imitation'}
    assert named(monkeypatch, 'made-up', fake, allowed={'imitation': 'a file can not open the list'}) == {'imitation'}
    assert named(monkeypatch, 'made-up', fake, curve=WHY) == {'imitation'}, 'a reason is for true arcs'
    assert named(monkeypatch, 'cog', fake) == set()
    part = Icon(line(*rim(9, sides)[:sides // 2]))
    assert named(monkeypatch, 'made-up', part) == {'imitation'}


def test_our_own_round_forms_are_no_imitation(monkeypatch):
    assert named(monkeypatch, 'made-up', Icon(circle())) == set()
    assert named(monkeypatch, 'made-up', library.load('heart').icon) == set()


def test_the_list_of_imitations_is_closed():
    assert set(check.IMITATIONS) == {'cog'}


def test_the_reason_is_read_from_the_file(tmp_path, monkeypatch):
    monkeypatch.setattr(library, 'ROOT', tmp_path)
    (tmp_path / 'variants').mkdir()
    text = 'from softstone_icons.parts import *\n{}\n\ndef draw():\n    return Icon(body(wheel(12, 12, 10)))\n'
    for k, why in ((1, ''), (2, f'CURVE = {WHY!r}')):
        (tmp_path / f'variants/round-{k}.py').write_text(text.format(why))
    assert {rule for _, rule, _ in check.faults('variants/round-1')} == {'reason'}
    assert library.load('variants/round-2').curve == WHY
    assert check.faults('variants/round-2') == []


def test_an_icon_that_cannot_be_read_is_named_not_thrown():
    assert check.faults('no-such-icon')[0][1] == 'draws'


def test_every_rule_is_tested():
    tested = {*WRONG, 'about', 'corner', 'outline', 'curve', 'reason', 'imitation'}
    assert set(check.RULES) - tested == {'svg'}, 'svg cannot be broken from here: path_data writes nothing else'


def test_variations_need_no_words(tmp_path, monkeypatch):
    monkeypatch.setattr(library, 'ROOT', tmp_path)
    monkeypatch.setattr(library, 'VARIANTS', tmp_path / 'variants')
    (tmp_path / 'variants').mkdir()
    for k in (1, 2):
        text = 'from softstone_icons.parts import *\n\n\ndef draw():\n    return Icon(circle())\n'
        (tmp_path / f'variants/made-up-{k}.py').write_text(text)
    assert library.variants('made-up') == ['variants/made-up-1', 'variants/made-up-2']
    assert check.faults('variants/made-up-1') == []
