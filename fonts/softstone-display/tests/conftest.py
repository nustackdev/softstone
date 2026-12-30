import pytest
from fontTools.ttLib import TTFont

from softstone_display import build
from softstone_display.measures import WEIGHTS


@pytest.fixture(scope='session', params=WEIGHTS, ids=lambda w: w.name)
def weight(request):
    """each weight in turn: a test that asks for this, or for the fonts below, runs for all of them"""
    return request.param


@pytest.fixture(scope='session')
def fresh(weight, tmp_path_factory):
    """the three files of the weight, built from the sources as they are now: {'otf': path, ...}"""
    return {file.suffix[1:]: file for file in build.write(weight, tmp_path_factory.mktemp('fonts'))}


@pytest.fixture(scope='session')
def fonts(fresh):
    """the same, open"""
    return {kind: TTFont(file) for kind, file in fresh.items()}
