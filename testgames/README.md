# spellweavers-testgames

Selected test games from the spellweavers engine, for testing clients that store matches between turns. Together the
games drive every state and effect key a client has to save off its default value at least once, so a client can
replay them through its own storage and compare the result with the engine run in memory.

Install it next to the engine, from the same tag (the first release with it is v2026.12.3):

    pip install "spellweavers-testgames @ git+https://github.com/BioLogIn001/spellweavers-engine@vYYYY.M.N#subdirectory=testgames"

```python
import spellweavers_testgames as tg

for name in tg.game_names('warlocks'):
    orders = tg.load_game('warlocks', name)
print(tg.manifest()['rulesets']['warlocks']['uncovered'])

for name, teams in tg.multiplayer_games('spellbinder').items():
    orders = tg.load_game('spellbinder', name)  # teams: e.g. [1, 2, 3] melee, [1, 2, 1, 2] 2v2
```

The games are copies of games in the engine's `tests_warlocks/` and `tests_spellbinder/`: two-player games picked for
key coverage, plus a few hand-picked multi-player games (`MULTIPLAYER` in the sync script) with their team layout, the
team id of each participant (from the engine tests' player setups). The first release with multi-player games is
v2026.12.4.

A ruleset may borrow games from the other ruleset's tests (`BORROWED` in the sync script), played under its own rules:
Warlocks borrows Spellbinder games for the keys its own tests never drive (they cover only what Warlocks changes) and
for its multi-player games. The ruleset's own games are picked first; borrowed games only add the keys they leave
uncovered. The manifest's `borrowed` entry lists each borrowed game with the ruleset it comes from. No engine test
asserts how a borrowed game ends under the borrowing ruleset: these games are storage round-trips for clients. The
first release with borrowed games is the next one after v2026.12.4.

Before each
release, after bumping the engine version, run `py testgames/sync_testgames.py`: it replays the games, updates the
selection, the copies, `manifest.json` and this package's version. Review the manifest diff and commit it with the
release. `tests_core/tests_testgames.py` fails if the copies or the version fall behind.
