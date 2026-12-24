# Usage

Requires Python 3.12 or newer; no other dependencies. Rulesets included: Warlocks (RavenBlack's Warlocks, ParaFC Maladroit) and Spellbinder (Bartle's original rules).

**Use it in another project:** install a release from GitHub, updating the version as necessary: `pip install git+https://github.com/BioLogIn001/spellweavers-engine.git@v2026.12.7`. [CHANGELOG.md](CHANGELOG.md) lists what changed in each release.

**Build a client:** [docs/client-contract.md](docs/client-contract.md) describes how to run a match and what the engine guarantees. `match_process_json()` in [src/spellweavers/engine.py](src/spellweavers/engine.py) is a short working example: it plays a whole match from a JSON file. To test how your client stores matches, install the companion package spellweavers-testgames from the same tag (see [testgames/README.md](testgames/README.md)).

**Replay a single game:** from a copy of the repository, after `pip install -e .`:

    python spellweavers_rungame.py -f=tests_warlocks/<game>.json
    python spellweavers_rungame.py -f=tests_spellbinder/<game>.json -s=2

`-h` lists all the options.

**Run the tests:** `pip install --group dev` (pip 25.1+), then `pytest`, both from the repository root.

# Goals

This project is a freely available version of the core game engine (source included, non-commercial license) that strives to support multiple rulesets (spellbooks), which hopefully would:
- allow for easier re-creation and preservation of various rulesets
- allow for easier creation of new rulesets and thus updates to game balance
- provide the foundation for future web client with improved functionality, and possibly an API interface for existing and future mobile clients.

# History

In 1977 Richard A. Bartle (https://en.wikipedia.org/wiki/Richard_Bartle) created a pencil-and-paper game Spellbinder (a.k.a. Waving Hands). In this game players cast various spells by creating sequences of gestures with their two hands. You can read more at Bartle's website and at Wikipedia:
https://mud.co.uk/richard/spellbnd.htm, https://en.wikipedia.org/wiki/Spellbinder_(paper-and-pencil_game)

The game had a number of implementations (some of which are mentioned in the articles above), some with their own rulesets (spellbooks). Most of those implementations were no longer available in early 2023, and some (like mortalspell.com) are not mentioned in the articles above either.

Probably the most popular version during the last 15+ years is the web version of the game named Warlocks and implemented by RavenBlack (https://games.ravenblack.net) back in early 2000s. This version also probably has the best available ruleset variation (ParaFC Maladroit) in terms of (meta)game balance, based on limited testing and discussions done by the community at Slartucker's Refuge: https://slarty.proboards.com/.

In early 2020s a mobile game client was introduced by Galbarad (https://github.com/Pz1c/WavingHands); it acts as a 3rd party front-end to Warlocks web version, but, probably, it has to do by parsing Warlocks HTML output, which introduces some other challenges and limits it's functionality.

# License

CC BY-NC-SA 4.0, see [LICENSE.md](LICENSE.md).
