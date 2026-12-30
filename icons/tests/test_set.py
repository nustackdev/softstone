"""The set as a product: nothing approved has moved, the files are current, and every icon says what it is."""
import json
import re

import pytest

from lock import locked, moved, refusal, same
from softstone_icons import check
from softstone_icons.build import CATALOGUE, OUT, SVG, catalogue, every_path
from softstone_icons.library import CATEGORIES, ROOT, STATES, listed, load, names
from softstone_icons.plan import batches


def test_nothing_locked_moves():
    every_path(names())
    assert {name: moved(name) for name in locked() if moved(name)} == {}


def test_approved_icons_are_locked_and_drafts_are_not():
    assert locked() == names('approved')


def test_every_icon_passes_the_check():
    assert {name: bad for name, bad in check.check(names()).items() if bad} == {}


def test_the_svgs_are_current():
    old = []
    for name, both in every_path(names()).items():
        for state, data in zip(STATES, both):
            file = OUT / state / f'{name}.svg'
            text = file.read_text() if file.exists() else ''
            path = re.search(r' d="([^"]*)"', text)
            if not path or text != SVG.format(path[1]) or not same(path[1], data):
                old.append(f'{state}/{name}')
    assert old == [], 'run python -m softstone_icons.build'


@pytest.mark.parametrize('state', STATES)
def test_svg_holds_the_icons_and_nothing_else(state):
    assert {file.name for file in (OUT / state).iterdir()} == {f'{name}.svg' for name in names()}


def test_two_icons_are_never_the_same():
    drawn = every_path(names())
    assert len({both for both in drawn.values()}) == len(drawn)


def test_the_list_and_the_files_agree():
    """An icon outside the list is fine, one in another category than the list says is not."""
    wanted = listed()
    assert set(wanted.values()) == set(CATEGORIES)
    assert {n: load(n).category for n in names() if wanted.get(n, load(n).category) != load(n).category} == {}


def test_batches_hold_every_listed_icon_once_at_most():
    some = [name for _, batch in batches().values() for name in batch]
    assert len(some) == len(set(some)) and set(some) <= set(listed())
    assert set(listed()) - set(names()) <= set(some), 'an open icon is in no batch'
    assert all(len(batch) <= 40 for _, batch in batches().values())


def test_catalogue_knows_every_icon():
    about = json.loads(catalogue())
    assert list(about) == names()
    assert all(entry['tags'] and entry['category'] in CATEGORIES for entry in about.values())
    assert all(load(name).lucide for name in names())


def test_the_catalogue_is_current():
    assert CATALOGUE.read_text() == catalogue(), 'run python -m softstone_icons.build'


def test_a_draft_and_an_unknown_icon_cannot_be_locked():
    drafts = names('draft')
    assert refusal('no-such-icon')
    assert all('draft' in refusal(name) for name in drafts[:3])
    assert all(refusal(name) is None for name in names('approved')[:3])


def test_links_in_the_docs_lead_somewhere():
    lost = []
    for page in [*ROOT.glob('*.md'), *(ROOT / 'docs').glob('*.md')]:
        for link in re.findall(r'\]\(([^)#]+)', page.read_text()):
            if '://' not in link and not (page.parent / link).exists():
                lost.append(f'{page.name}: {link}')
    assert lost == []
