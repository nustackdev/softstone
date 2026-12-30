"""The specimen builds from the sources, and a blind sheet cannot give its key away."""
import json

import build as specimen
import render
from softstone_icons.library import load, names


def test_the_specimen_shows_every_icon():
    page = specimen.page()
    assert page.count('<article><h3>') >= len(names('approved'))
    assert all(f'<h3>{name}</h3>' in page for name in names('approved'))
    assert all(f'<span>{name}</span>' in page for name in names('draft'))
    assert '{{' not in page


def test_lucide_is_there_for_every_icon():
    assert [name for name in names() if load(name).lucide not in render.LUCIDE] == []


class NoChrome:
    """takes the place of the studio and remembers the files"""

    def __init__(self):
        self.files = []

    def pixels(self, *_):
        return ''

    def shoot(self, body, file, width, scale):
        assert not any(name in body for name in names() if '-' in name), 'a name on a blind sheet'
        self.files.append(file)


def test_the_key_of_a_blind_sheet_lies_in_another_folder(tmp_path):
    studio, some = NoChrome(), names()[:9]
    render.blind(studio, 7, some, tmp_path)
    key = tmp_path / 'keys/blind-7.json'
    assert sorted(json.loads(key.read_text()).values()) == sorted(some)
    assert {file.parent for file in studio.files} == {tmp_path / 'blind-7'}
    assert key.parent not in {file.parent for file in studio.files}
