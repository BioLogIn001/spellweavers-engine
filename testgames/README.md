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
```

The games are copies of two-player games in the engine's `tests_warlocks/` and `tests_spellbinder/`. Before each
release, after bumping the engine version, run `py testgames/sync_testgames.py`: it replays the games, updates the
selection, the copies, `manifest.json` and this package's version. Review the manifest diff and commit it with the
release. `tests_core/tests_testgames.py` fails if the copies or the version fall behind.
