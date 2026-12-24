"""The spellweavers-testgames package must match the engine release it ships with.

Catches a release where testgames/sync_testgames.py was not run: a game edited in tests_<ruleset>/ (or in the tests a
ruleset borrows it from) but not re-copied,
a manifest that lists other files than the package holds, or a version left behind. (Whether the selection itself is
up to date is checked by `python testgames/sync_testgames.py --check`, which replays every game.)
"""

import json
import tomllib
from pathlib import Path

from tests_core.players_init import PLAYERS_3, PLAYERS_4

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_DIR = ROOT / 'testgames' / 'spellweavers_testgames'


def _version(pyproject: Path) -> str:
    version: str = tomllib.loads(pyproject.read_text(encoding='utf-8'))['project']['version']
    return version


def _manifest() -> dict:
    manifest: dict = json.loads((PACKAGE_DIR / 'manifest.json').read_text(encoding='utf-8'))
    return manifest


def _source(ruleset: str, entry: dict, name: str) -> Path:
    """The engine test a package game was copied from: the ruleset's own tests, or the ruleset it borrows it from."""
    source: str = entry['borrowed'].get(name, ruleset)
    return ROOT / ('tests_' + source) / name


def test_testgames_version_matches_engine():
    engine = _version(ROOT / 'pyproject.toml')
    assert _version(ROOT / 'testgames' / 'pyproject.toml') == engine
    assert _manifest()['engine_version'] == engine


def test_testgames_are_exact_copies_of_listed_games():
    for ruleset, entry in _manifest()['rulesets'].items():
        present = sorted(path.name for path in (PACKAGE_DIR / ruleset).glob('*.json'))
        listed = sorted([*entry['games'], *entry['multiplayer']])
        assert present == listed, f'{ruleset}: package files differ from manifest.json'
        assert set(entry['borrowed']) <= set(listed), f'{ruleset}: borrowed games the package does not hold'
        for name in present:
            copy = (PACKAGE_DIR / ruleset / name).read_bytes()
            source = _source(ruleset, entry, name).read_bytes()
            assert copy == source, f'{ruleset}/{name} differs from its source: run testgames/sync_testgames.py'


def test_multiplayer_teams_match_the_player_setups():
    """Each multi-player game lists the teams of the engine tests' player setup for its participant count."""
    setups = {3: PLAYERS_3, 4: PLAYERS_4}
    for ruleset, entry in _manifest()['rulesets'].items():
        for name, game in entry['multiplayer'].items():
            records = json.loads(_source(ruleset, entry, name).read_text(encoding='utf-8'))
            count = len({int(r['participantID']) for r in records.values()})
            assert game['teams'] == [player['team_id'] for player in setups[count]], f'{ruleset}/{name}'
