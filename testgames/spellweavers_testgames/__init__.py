"""Selected spellweavers engine test games, for testing clients that store matches.

The games are copies of games from the engine's tests_<ruleset>/ folders. testgames/sync_testgames.py picks two-player
games so that together they drive every state and effect key a client has to save off its default value at least
once, and adds a few hand-picked multi-player games (a melee, a team game). A ruleset may borrow games from the other
ruleset's tests, played under its own rules. manifest.json lists the two-player games with the keys each one covers,
the keys no two-player game covers, the multi-player games with their teams, and the borrowed games with the ruleset
each one comes from.
"""

import json
from importlib.resources import files

RULESETS = ('warlocks', 'spellbinder')


def manifest() -> dict:
    """The selection: engine_version, and per ruleset the games with their keys and the uncovered keys."""
    data: dict = json.loads(files(__name__).joinpath('manifest.json').read_text(encoding='utf-8'))
    return data


def multiplayer_games(ruleset: str) -> dict[str, list[int]]:
    """The multi-player games of a ruleset: file name -> team id of each participant, participant 1 first.

    E.g. [1, 2, 3] is a melee of three, [1, 2, 1, 2] a 2v2 (participants 1 and 3 against 2 and 4).
    """
    games: dict = manifest()['rulesets'][ruleset]['multiplayer']
    return {name: list(entry['teams']) for name, entry in games.items()}


def game_names(ruleset: str) -> list[str]:
    """File names of the selected two-player games for a ruleset ('warlocks' or 'spellbinder')."""
    return sorted(manifest()['rulesets'][ruleset]['games'])


def load_game(ruleset: str, name: str) -> dict:
    """One game's orders (two-player or multi-player), in the engine test JSON format (records keyed a1, b1...)."""
    game: dict = json.loads(files(__name__).joinpath(ruleset, name).read_text(encoding='utf-8'))
    return game
