"""Pick the games for the spellweavers-testgames package and copy them in.

Run from anywhere, before a release and after bumping the engine version in pyproject.toml:

    py testgames/sync_testgames.py           # update the copies, manifest.json and the package version
    py testgames/sync_testgames.py --check   # only report; exit code 1 if anything would change

A game covers a key when some actor holds a non-default value for that state or effect key at some turn: that is
when a client has to save the key, so the selection gives clients a round-trip test for every key. Only two-player
games are considered for now.

The selection is sticky: games picked last time are kept, games are added only for keys nobody covers, and a pick is
dropped only when the other picks cover all its keys. So the manifest diff at release shows real changes only.
"""

import json
import re
import sys
import tomllib
from pathlib import Path

from spellweavers.engine import match_process_json

ROOT = Path(__file__).resolve().parent.parent
PACKAGE_DIR = ROOT / 'testgames' / 'spellweavers_testgames'
MANIFEST = PACKAGE_DIR / 'manifest.json'
PYPROJECT = ROOT / 'testgames' / 'pyproject.toml'

# ruleset folder name -> spellbook code
RULESETS = {'warlocks': 'Warlocks', 'spellbinder': 'Spellbinder'}

# The match ID written in the engine's test games
MATCH_ID = 123456

PLAYERS: list[dict[str, str | int]] = [
    {'player_id': 1, 'player_name': 'p1', 'gender': 0, 'team_id': 1, 'lang': 'en'},
    {'player_id': 2, 'player_name': 'p2', 'gender': 0, 'team_id': 2, 'lang': 'en'},
]


def engine_version() -> str:
    version: str = tomllib.loads((ROOT / 'pyproject.toml').read_text(encoding='utf-8'))['project']['version']
    return version


def is_two_player(path: Path) -> bool:
    records = json.loads(path.read_text(encoding='utf-8'))
    return {int(r['participantID']) for r in records.values()} == {1, 2}


def scan_actor(actor, prefix: str, covered: set[str], universe: set[str]) -> None:
    """Add the actor's template keys to universe, and the keys it ever held off their default to covered."""
    for scope, template, history in (
        (prefix + '_state', actor.get_states_template(), actor.states),
        (prefix + '_effect', actor.get_effects_template(), actor.effects),
    ):
        universe.update(scope + ':' + key for key in template)
        for turn_values in history.values():
            for key, value in turn_values.items():
                if key in template and value != template[key]:
                    covered.add(scope + ':' + key)


def scan_game(path: Path, spellbook_code: str) -> tuple[set[str], set[str]]:
    """Play a game in memory; return the keys it covers and the template keys it saw."""
    match_data = match_process_json(MATCH_ID, spellbook_code, PLAYERS, str(path))
    covered: set[str] = set()
    universe: set[str] = set()
    for participant in match_data.participant_list:
        scan_actor(participant, 'p', covered, universe)
    for monster in match_data.monster_list:
        scan_actor(monster, 'm', covered, universe)
    return covered, universe


def select(coverage: dict[str, set[str]], previous: list[str]) -> list[str]:
    """Sticky set cover: keep previous picks, add the biggest gain until done, then drop redundant picks."""
    needed = set().union(*coverage.values())
    chosen = [name for name in previous if name in coverage]
    covered = set().union(*(coverage[name] for name in chosen))
    while needed - covered:
        # sorted() makes ties go to the first name
        best = max(sorted(coverage), key=lambda name: len(coverage[name] & (needed - covered)))
        chosen.append(best)
        covered |= coverage[best]
    for name in sorted(chosen, key=lambda name: (len(coverage[name]), name)):
        others = set().union(*(coverage[other] for other in chosen if other != name))
        if coverage[name] <= others:
            chosen.remove(name)
    return sorted(chosen)


def build() -> dict[Path, bytes]:
    """Every file the package should hold, with its content."""
    previous = json.loads(MANIFEST.read_text(encoding='utf-8'))['rulesets'] if MANIFEST.exists() else {}
    version = engine_version()
    wanted: dict[Path, bytes] = {}
    manifest: dict = {'engine_version': version, 'rulesets': {}}

    for ruleset, spellbook_code in RULESETS.items():
        source_dir = ROOT / ('tests_' + ruleset)
        coverage: dict[str, set[str]] = {}
        universe: set[str] = set()
        for path in sorted(source_dir.glob('*.json')):
            if not is_two_player(path):
                continue
            covered, seen = scan_game(path, spellbook_code)
            coverage[path.name] = covered
            universe |= seen

        before = sorted(previous.get(ruleset, {}).get('games', {}))
        chosen = select(coverage, before)
        uncovered = sorted(universe - set().union(*coverage.values()))
        print(
            f'{ruleset}: {len(coverage)} two-player games, {len(universe)} keys, '
            f'{len(chosen)} picked, {len(uncovered)} uncovered'
        )
        for name in sorted(set(chosen) - set(before)):
            print(f'  + {name}')
        for name in sorted(set(before) - set(chosen)):
            print(f'  - {name}')

        manifest['rulesets'][ruleset] = {
            'games': {name: sorted(coverage[name]) for name in chosen},
            'uncovered': uncovered,
        }
        for name in chosen:
            wanted[PACKAGE_DIR / ruleset / name] = (source_dir / name).read_bytes()

    wanted[MANIFEST] = (json.dumps(manifest, indent=2, sort_keys=True) + '\n').encode('utf-8')
    pyproject = PYPROJECT.read_text(encoding='utf-8')
    pyproject = re.sub(r'(?m)^version = ".*"$', f'version = "{version}"', pyproject, count=1)
    wanted[PYPROJECT] = pyproject.encode('utf-8')
    return wanted


def main(check: bool) -> int:
    wanted = build()
    present = {path for ruleset in RULESETS for path in (PACKAGE_DIR / ruleset).glob('*.json')}
    changes = [path for path, data in wanted.items() if not path.exists() or path.read_bytes() != data]
    removals = sorted(present - set(wanted))

    for path in changes:
        print(('would update ' if check else 'updated ') + str(path.relative_to(ROOT)))
    for path in removals:
        print(('would remove ' if check else 'removed ') + str(path.relative_to(ROOT)))
    if check:
        return 1 if changes or removals else 0

    for path in changes:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(wanted[path])
    for path in removals:
        path.unlink()
    return 0


if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv[1:]))
