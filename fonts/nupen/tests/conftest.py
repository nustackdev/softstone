import pytest
from fontTools.ttLib import TTFont

from nupen import build
from nupen.measures import BOLD


@pytest.fixture(scope='session')
def fresh(tmp_path_factory):
    """the three files of Bold, built from the sources as they are now: {'otf': path, ...}"""
    return {file.suffix[1:]: file for file in build.write(BOLD, tmp_path_factory.mktemp('fonts'))}


@pytest.fixture(scope='session')
def fonts(fresh):
    """the same, open"""
    return {kind: TTFont(file) for kind, file in fresh.items()}
