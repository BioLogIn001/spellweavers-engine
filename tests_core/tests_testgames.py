"""The spellweavers-testgames package must match the engine release it ships with.

Catches a release where testgames/sync_testgames.py was not run: a game edited in tests_<ruleset>/ but not re-copied,
a manifest that lists other files than the package holds, or a version left behind. (Whether the selection itself is
up to date is checked by `py testgames/sync_testgames.py --check`, which replays every game.)
"""

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_DIR = ROOT / 'testgames' / 'spellweavers_testgames'


def _version(pyproject: Path) -> str:
    version: str = tomllib.loads(pyproject.read_text(encoding='utf-8'))['project']['version']
    return version


def _manifest() -> dict:
    manifest: dict = json.loads((PACKAGE_DIR / 'manifest.json').read_text(encoding='utf-8'))
    return manifest


def test_testgames_version_matches_engine():
    engine = _version(ROOT / 'pyproject.toml')
    assert _version(ROOT / 'testgames' / 'pyproject.toml') == engine
    assert _manifest()['engine_version'] == engine


def test_testgames_are_exact_copies_of_listed_games():
    for ruleset, entry in _manifest()['rulesets'].items():
        present = sorted(path.name for path in (PACKAGE_DIR / ruleset).glob('*.json'))
        assert present == sorted(entry['games']), f'{ruleset}: package files differ from manifest.json'
        for name in present:
            copy = (PACKAGE_DIR / ruleset / name).read_bytes()
            source = (ROOT / ('tests_' + ruleset) / name).read_bytes()
            assert copy == source, f'{ruleset}/{name} differs from its source: run testgames/sync_testgames.py'
