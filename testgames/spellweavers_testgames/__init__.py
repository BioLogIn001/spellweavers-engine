"""Selected spellweavers engine test games, for testing clients that store matches.

The games are copies of two-player games from the engine's tests_<ruleset>/ folders. testgames/sync_testgames.py picks
them so that together they drive every state and effect key a client has to save off its default value at least once.
manifest.json lists the games, the keys each one covers, and the keys no two-player game covers.
"""

import json
from importlib.resources import files

RULESETS = ('warlocks', 'spellbinder')


def manifest() -> dict:
    """The selection: engine_version, and per ruleset the games with their keys and the uncovered keys."""
    data: dict = json.loads(files(__name__).joinpath('manifest.json').read_text(encoding='utf-8'))
    return data


def game_names(ruleset: str) -> list[str]:
    """File names of the selected games for a ruleset ('warlocks' or 'spellbinder')."""
    return sorted(manifest()['rulesets'][ruleset]['games'])


def load_game(ruleset: str, name: str) -> dict:
    """One game's orders, in the engine's test JSON format (records keyed a1, b1, a2...)."""
    game: dict = json.loads(files(__name__).joinpath(ruleset, name).read_text(encoding='utf-8'))
    return game
