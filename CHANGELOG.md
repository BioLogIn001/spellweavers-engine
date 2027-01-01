# Changelog

All notable changes to the spellweavers engine.
Versions follow CalVer `YYYY.M.N`: release year, release month, and a counter
within the month. Read the **Breaking** section before upgrading. **Rules** lists
changes to game outcomes: matches replayed on a newer version may give different results.

## [Unreleased]

## [2027.1.1] - 2027-01-01

### Rules
- (#103) Turns on which a wizard makes no gestures, such as the opponent's hasted turns, no longer break a long spell. The engine looked for the spell's gestures in the last 9 turns instead of the last 8 gestures, so with two hasted turns between the gestures of Finger of Death (`PWPFSSSD`) the wizard cast Missile instead. Both rulesets.

### Added
- Client contract: `MatchData.get_status_actor_by_id(actor_id, turn_num=None)` returns the status of a participant or a monster as a dict ready for JSON (HP, alive or surrendered, effects with the turns left, the banked spell, a monster's controller and attack target), with IDs and codes that the client turns into texts. `MatchData.get_effect_name(code)`, the name of an effect, joins the contract for this. The status line (`get_status_string_actor_by_id`) stays, now made from the dict; its text is unchanged. Both rulesets.
- Client contract: `SpellBook.get_pattern_progress(match_data, participant_id, pov_id)` returns the spell patterns each hand of a participant has started, as the viewer sees it, with the number of gestures made and how many of those are hidden from the viewer. A hidden gesture can be any gesture, so it fits every pattern; the client decides what to show. Both rulesets.

### Fixed
- (#104) `SpellBook.match_spell_pattern_monsters` treats a gesture the viewer can't see as any gesture: a hand that shows `S` and then a hidden gesture may summon a goblin (`SFW`), so clients can offer it as a target. Before, a hidden gesture matched nothing, and the hands of an invisible wizard, or all other hands for a blind one, were left out. Game results are unchanged. Both rulesets.
- The log line for a Fireball at a target with Resist Heat reads "flames roar around *name*, who stands calmly in the inferno."; before, it said "*name*. they stands calmly in the inferno." Both rulesets.

## [2026.12.8] - 2026-12-25

### Breaking
- `MatchData.get_log_string_by_log_id(log_id, pov_id)` no longer takes `turn_num`: whether the viewer can see the line is always checked on the log entry's own turn. Before, a client that passed another turn could show a hidden line or hide a visible one. Remove the argument from the call.
- `MatchData.get_status_string_actor_by_id(actor_id, turn_num=None)`: leave `turn_num` out (or pass None) for the current turn. 0 now means turn 0; before, it meant the current turn.
- A spell banked with Delay Effect is stored as a plain dict of numbers and strings, not as a `Spell` object: `states[turn]['delayed_spell']` and `Participant.get_delayed_spell(turn)` hold `id`, `notation`, `caster_id`, `orders_by_id`, `target_id`, `used_hand`, `cast_turn`, `duration` and `flags`, or None. A client saves the dict as JSON and puts it back unchanged; the engine makes the spell from it when it is fired. States saved with an older version while a spell was banked must be converted. The `Spell` object and `SpellBook.get_new_spell_by_id` leave the client contract, and the method is removed.

### Fixed
- `validate_json_order` and `parse_json_order` no longer raise on malformed number strings: characters such as a superscript two, which Python counts as digits but can't convert, or strings thousands of digits long. A string of more than 9 digits, or with such a character, is now treated like any other invalid value. A gesture must be exactly one valid gesture; before, a longer string was read by its first character.
- An elemental that merges into a new one of the same type now records the turn it was destroyed (`turn_destroyed`), like any other destroyed monster; before, it stayed -1. Game results and log lines are unchanged. Both rulesets.
- `get_gesture_filtered` returns an empty string for a participant with no gestures yet, before turn 1 is played; before, it raised a KeyError.

### Changed
- `spellweavers_rungame.py`: `-h` lists the options, and `-s` (the ruleset) is optional, 1 (Warlocks) by default. A bad value or a missing file now stops with a message; before, a bad `-p`, `-pov` or `-l` was silently replaced by the default. The options themselves are unchanged.
- The log line for banking a spell (Delay Effect) names the spell: "*name* banks Shield for later." (new log code `effectDelaySpellNamed`). The spell was already public, in the player's status line; its target is still not shown. The old code `effectDelaySpell` keeps its text for logs stored before. The Delay Effect rules texts now say what is visible. Both rulesets.

## [2026.12.7] - 2026-12-19

### Rules
- Charm Person: when the charmer gives no charm order for the victim, the victim's right hand makes no gesture, as with an order for a hand that isn't the victim's (and as Paralysis picks the right hand when no hand is ordered). Before, the victim's gestures were left as they ordered them, while the log said the right hand was charmed; in Spellbinder, a permanent Charm Person with no order on its first turn then repeated the victim's own right-hand gesture on every later turn and ignored the charmer's orders. Both rulesets.
- Paralysis: when the caster gives no paralyze order for the victim, the right hand is paralyzed (as before) and is now remembered, so the same caster's Paralysis on the next turn keeps the right hand, as it would after an order for it. Before, the caster picked a hand again. Both rulesets.

### Added
- Client contract: Participant `affected_by_delay_effect`, `affected_by_permanency` and `get_delayed_spell`, the checks the turn itself uses for the Delay Effect, Permanency and fire-the-banked-spell orders. A new "Order options" section in `docs/client-contract.md` says what an order form should offer and which engine member answers each question, read as the turn opens.
- Client contract: `MatchData.may_commit_suicide(participant_id)`, the suicide rule (permanent Paralysis, Amnesia, Charm Person, and in Spellbinder Confusion). The clean-up phase now calls it too, so clients and the turn read one rule.
- Client contract: `SpellBook.SPELL_TARGET_ALIVE_ONLY` (whether spells may target the dead) and the new `SpellBook.get_ids_banked_summon_targets(match_data)`: the banked summon IDs of living participants who hold a banked summon as the turn opens, worth offering as spell and attack targets.
- Client contract: `MatchData.ATTACK_TARGET_ALIVE_ONLY`, true in both rulesets: monsters attack only the living, and an attack order at a dead target sends the monster at nobody. The attack phase reads it.
- Client contract: `SpellBook.get_paralysis_victims(match_data, caster_id)` and `SpellBook.get_charm_person_victims(match_data, caster_id)`: the victims whose hand the caster sets this turn, each mapped to the hand the effect repeats, or to 0 when the caster picks (`paralyzeOrders`, `charmOrders`). The "Order options" section in `docs/client-contract.md` explains them.
- Client contract: `SpellBook.get_gesture_options(match_data, participant_id)`: for each hand, the gestures whose choice can count as the turn opens: one gesture when an effect sets it (Amnesia, Paralysis kept by the same caster, a repeated permanent Confusion or Charm Person; after Fear), an empty list when the hand copies the other hand (Maladroitness), otherwise `valid_gestures` or, under Fear, `valid_gestures_feared`; None when the participant makes no gestures this turn.

### Changed
- The gesture step reads Paralysis and Charm Person through the same per-victim checks as the new contract functions (whether the effect acts this turn, whether it repeats a hand), so the turn and the order options follow one rule. Game results and log lines are unchanged.
- The gesture step also reads the gestures that Paralysis, Amnesia and a permanent Charm Person repeat, and whether a permanent Confusion repeats, through the helpers `get_gesture_options` uses. Game results and log lines are unchanged.

## [2026.12.6] - 2026-12-18

### Rules
- (#101) An order to make a spell permanent uses Permanency up, and logs the attempt, whenever the selected hand casts a spell, even one that can't be made permanent; before, such an order did nothing and Permanency stayed for a later spell. An order for a hand that casts no spell is still ignored, as for Delay Effect; the Permanency and Delay Effect rules texts now say so. Both rulesets.
- (#97) The monster of a fired banked summon (Delay Effect) can be targeted and directed on the turn it appears, through its summoner's banked summon ID (participant ID x 10 + 4). That turn, spells and attacks aimed at the ID reach the monster, and its controller directs it with an attack order for the ID; on other turns, whatever is aimed at the ID goes to nobody. A hand still reaches only the monster it summons this turn, even when a banked summon fires on the same turn, and an attack order given on the turn the spell was banked is still dropped. Before, nothing could be aimed at the fired monster on its first turn, and it attacked a random opponent of its controller. The Delay Effect rules texts explain the new target. Both rulesets.
- (#102) A spell banked (Delay Effect) at a monster summoned that turn, through a hand or a banked summon ID, stays aimed at that monster: once the turn's spells are cast, the banked spell's target becomes the monster, or nobody if none was summoned. When fired, it hits the monster if it is still there and goes to nobody otherwise, as a spell banked at any monster does. Before, such a spell always went to nobody. The Delay Effect rules texts now say so. Both rulesets.
- A banked spell (Delay Effect) is fired at its target looked up as when it was cast: where spells can target the dead, a dead target stays. A Raise Dead banked at a dead monster or participant now raises them when fired, as a Raise Dead cast directly does; before, it went to nobody. Other spells banked at a target that is dead when they are fired still go to nobody. Spellbinder only: Warlocks has no Raise Dead.

### Added
- (#97) Client contract: Participant `banked_summon_id`, set by `set_hands_ids`. `get_ids_targets` includes it, `get_name_by_id(..., search_hands=True)` names it ("*name* banked summon"), and spells aimed at it log the new cast line `castGenericBankedSummon`. A new "Target IDs" entry in `docs/client-contract.md` explains participant, hand, banked summon and monster IDs.

### Changed
- (#97) The monster of a fired banked summon records the turn it was fired as `turn_created` (before: the turn the spell was banked, so its `states` and `effects` began on turns when it didn't exist yet), and its summoner's `banked_summon_id` as `summoner_hand_id` (before: the hand that cast the banked spell). Its pronouns still come from the turn the spell was cast, so replayed matches keep them.
- (#102) A spell banked at a hand or a banked summon ID is stored (`states[turn]['delayed_spell']`) with the monster's ID, or 0, as its `target_id` from the turn it was banked; the "Target IDs" entry in `docs/client-contract.md` now says so. The cast line `castDelayedHand` (a fired banked spell at a hand) is gone from the text tables: such a spell always went to nobody, so the line never appeared.

## [2026.12.5] - 2026-12-17

### Added
- `spellweavers-testgames` ships Warlocks games borrowed from the Spellbinder tests and played under Warlocks rules, listed in a new `borrowed` entry of `manifest.json` with the ruleset each one comes from. Nine two-player games cover the keys no Warlocks test drives: `p_effect` `Amnesia`, `Permanency`; `p_state` `fireballed`, `blindness_held`, `invisibility_held`; `m_effect` `Haste`, `Protection`, `MShield`, `PShield`, `Disease`, `Poison`; `m_state` `fireballed`. The five Spellbinder multi-player games are now Warlocks multi-player games too; they end the same under both rulesets. The Warlocks selection keeps its own games: borrowed games only add the keys those leave uncovered. No engine test asserts how a borrowed game ends under Warlocks; they serve clients as storage round-trips.

### Fixed
- (#100) A monster's effects for a finished turn keep the values they had during that turn. Before, the end-of-turn tick-down was written into the finished turn itself, so a client showing a past turn saw a monster's one-turn effects (Shield, Counter-spell, Magic Mirror, a one-turn mind spell) as already gone and longer ones one lower. Game results and log lines are unchanged. With these values stored, the `spellweavers-testgames` games now also drive `m_effect` `Amnesia`, `Fear`, `MagicMirror` and `TimeStop` off their default; the selection changed accordingly. Both rulesets.

## [2026.12.4] - 2026-12-06

### Added
- `spellweavers-testgames` also ships five hand-picked Spellbinder multi-player games (four three-player melees and the 2v2), listed in a new `multiplayer` entry of `manifest.json` with the team id of each participant, and served by `multiplayer_games(ruleset)`. They cover a melee ending in a three-way draw, a melee ending with a survivor and a tie for second, a participant destroyed mid-game with their monsters left behind, monsters under Haste and Time Stop, and team play with random targets. The two-player key-coverage selection is unchanged.

## [2026.12.3] - 2026-12-06

### Added
- `spellweavers-testgames`, a companion package in `testgames/`, released with the engine under the same tag: two-player test games picked so that together they cover every state and effect key a client has to save, with a manifest of the keys each game covers. Install it with `pip install "spellweavers-testgames @ git+https://github.com/BioLogIn001/spellweavers-engine@vYYYY.M.N#subdirectory=testgames"`. Before each release, run `py testgames/sync_testgames.py`; `tests_core/tests_testgames.py` fails when the copies or the version fall behind.

## [2026.12.2] - 2026-12-06

### Rules
- (#99) A permanent Charm Person keeps repeating the charmed gesture after the charmed wizard is hit by Anti-Spell; before, the charmed hand showed "-" for the rest of the match. Spellbinder.

### Added
- (#67) `MatchData(match_id, match_seed=None)` and `match_process_json(..., match_seed=None)`: a secret per-match seed for random decisions (Confusion, random targets, monster pronouns, the order of monster names). Clients should pass one for new matches and store it with the match. Without a seed the engine keeps the old formula, so existing matches replay with the same results, but anyone who knows the match ID can recompute them. `docs/client-contract.md` has a new "Random results" section; `spellweavers_rungame.py` takes `-seed=N`.
- `get_gesture_filtered` is part of the client contract (and declared in core): one gesture as a viewer sees it, with antispelled turns shown as `-` or not (`respect_antispell`). The contract's new "Gestures" entry explains the gesture methods and which reading each ruleset's rules use.

### Fixed
- (#98) The Permanency line reads "a spell", so it makes sense when the cast line is hidden.

### Changed
- (#98) A viewer who cannot see a wizard's gestures that turn (blind viewer, invisible or time-stopped caster) no longer sees that wizard's cast lines either (`castGeneric*`, `castDelayed*`); the results stay visible. `get_log_string_by_log_id` returns an empty string for a hidden line. The Time Stop, Blindness and Invisibility descriptions say so.
- (#98) Miss and reflect lines (`castMisses*`, `castReflected*`) moved from `LOG_SPELLCAST` (2) to `LOG_COUNTERS_AND_DEFLECTS` (10), so `LOG_SPELLCAST` now holds only cast lines.

## [2026.12.1] - 2026-12-05

### Breaking
- (#81) `Spell.caster_id` is no longer changed by Magic Mirror: it always holds the wizard who made the gestures. Who gives the orders for the effect is in the new `Spell.orders_by_id`.
- (#87) A spell that misses (Blindness, Invisibility, a Magic Mirror that cannot send it back) now resolves at nobody: `make_precast_target_checks()` sets `spell.target_id` to 0 and always sets `spell.resolve`. `spell.resolve` is now cleared only by the Fire Storm / Ice Storm clash. In the log, the miss line is followed by the spell's nobody line.
- (#90) Participant states have two new keys, `blindness_held` and `invisibility_held`. States stored by an older version do not have them: a client restoring such states must fill the missing keys from `get_states_template()`.
- (#86) `DefaultActor.init_effects_and_states()` no longer takes `preserve_visibility`. Dispel Magic uses the new `remove_all_effects()` and leaves states untouched.
- (#92) `DefaultMatchData.attack_action` no longer takes `check_mindspells`: monster mind-spell checks moved to the new `check_mindspells_preattack`, called once per monster per attack phase. `WarlocksMatchData` overrides `check_mindspells_preattack` instead of `attack_action`.
- (#93) `kill_surrendered_participants()` and `revive_risen_participants()` no longer take `turn_num`.

### Rules
- (#89) Monsters attack only on normal turns, and a hasted or time-stopped turn is part of the normal turn before it. Haste cast at a monster during such a turn gives double attacks only on the next two normal turns, and Time Stop or a mind spell cast then has no effect. The Haste and Time Stop descriptions now say that monsters attack only on normal turns. Both rulesets.
- (#95) Elementals ignore Amnesia and Confusion and keep attacking everyone; before, Amnesia made an elemental attack nobody and Confusion made it attack one random target. The spells still clash with other mind spells. The Amnesia and Confusion descriptions now say so. Spellbinder.
- (#96) Raise Dead at a live target heals 5 HP (up to max HP) like a Cure and changes nothing else; before, it restored full HP and removed all effects, including Disease and Poison. Raise Dead and Finger of Death at the same live target cancel each other: the target neither dies nor is healed (before, Raise Dead still took full effect). The Raise Dead description now says so. Spellbinder.

### Added
- (#81) `Spell.orders_by_id`: who gives the orders for the effect (Paralysis, Charm Person, Charm Monster): the caster, or for a reflected spell the mirrored wizard or the monster's controller (0 / a dead id if none).
- (#90) Participant states `blindness_held` and `invisibility_held` hold a Blindness / Invisibility that waits for the next normal turn; Dispel Magic and Remove Enchantment clear them. While a value is held, `effects` shows no Blindness / Invisibility on the extra turns.
- (#93) Cleanup step `resolve_surrenders_eot`: logs surrenders, or voids a surrender whose wizard wins; it runs after the sickness deaths and before the match-end check.
- (#94) `DefaultMatchData.is_current_turn_normal()`.
- (#95) Log entry `effectMindSpellElemental` ("… is unaffected by the enchantment.") for an elemental that ignores a mind spell. Spellbinder.
- (#96) Cast-phase step `check_raise_dead_finger_of_death_clash`, after `check_elemental_spells_clash`.

### Fixed
- (#81) A spell reflected by Magic Mirror kept the mirror owner as its caster: a reflected WDDc (Spellbinder) / Clap of Lightning (Warlocks) used up the mirror owner's once-per-game charge, and a reflected summon recorded the mirror owner as summoner (and their hand). Both rulesets.
- (#81) Crash on summoning at a monster whose controller is dead, or at an elemental, and on a spell reflected off a mirrored monster with a dead controller. Both rulesets.
- (#82) Paralysis or Charm Person cast on a normal turn by a hasted wizard at a wizard who is not hasted never took effect: it was lost on the hasted turn that followed. Both rulesets.
- (#82) Paralysis delayed by an extra turn (a hasted victim with a caster who is not hasted, or a time-stopped turn) ignored the caster's hand order and always paralyzed the right hand. Both rulesets.
- (#82) After another wizard's extra turn, Paralysis, Amnesia and permanent Charm Person (Spellbinder) read the victim's "previous gesture" from that extra turn, where the victim made none: the affected hands showed no gesture, and the victim's gesture history came up a turn short. Both rulesets.
- (#82) Permanent Confusion did not carry over an extra turn the victim sat out: on the next turn the victim showed no gesture in either hand instead of repeating the confused hand and gesture. The Confusion log line always named the right hand, whichever hand was confused. Spellbinder.
- (#83) On a hasted turn, a wizard who was not hasted and did not act still got log lines for the mind spells on them (Paralysis, Charm Person, Amnesia, Fear, Confusion; Maladroitness in Warlocks), and for Disease/Poison. Both rulesets.
- (#84) Disease and Poison did not treat hasted and time-stopped turns as part of the round they extend. An extra turn right after the cast took the first stage, so the victim died a round early. In the last round, the victim died before the extra turns after the normal turn, and a hasted or time-stopping victim lost them. The stage line also repeated on hasted turns. The victim now dies at the end of the round's last extra turn, with one line per round. Both rulesets.
- (#84) Cure Heavy Wounds cast on the turn Disease lands did not cure it. Both rulesets.
- (#84) A second Disease or Poison during the countdown restarted it, so the victim lived longer. Both rulesets.
- (#85) Charm Monster kept its effect when another mind spell hit the same monster on the same turn: the other spells were cancelled, but the monster stayed charmed. Both rulesets.
- (#85) Mind spells stopped by Counter Spell still counted toward a clash: two of them logged "enchantments cancel each other out" although nothing landed, and at a target with a permanent mind spell they removed it. Both rulesets.
- (#85) Two mind spells cast at a target with a permanent mind spell removed the permanent spell. It now stays; a spell made permanent on the turn of the clash is still cancelled. Both rulesets.
- (#86) Dispel Magic erased a spell banked with Delay Effect, including one banked on the Dispel turn: firing it later did nothing. Both rulesets.
- (#86) Dispel Magic gave back the once-per-game WDDc (Spellbinder) / Clap of Lightning (Warlocks) charge, so a wizard who had used it could cast it again. Both rulesets.
- (#87) Counter Spell, Magic Mirror, the monster summons, Dispel Magic's shield and Raise Dead (Spellbinder) took effect although they missed: cast by a blind wizard, at an invisible target, or at a Magic Mirror that could not send them back. Both rulesets.
- (#87) A WDDc (Spellbinder) / Clap of Lightning (Warlocks) that missed did not use up the once-per-game charge. Both rulesets.
- (#88) Hasted turns counted against effects on monsters, but not against a wizard's: a monster's Protection and Haste ran out early, and Shield or Counter Spell cast on a monster on a normal turn did not cover the hasted turn after it. Both rulesets.
- (#88) A wizard's Magic Mirror cast on a normal turn also reflected spells on the hasted turn after it. It now ends with its turn, as the Haste description says. Both rulesets.
- (#89) End-of-turn ticking of effects on monsters is now aligned with wizards'. Spells cast at a monster during a time-stopped turn lasted a round longer than during a hasted turn: Shield, Counter Spell and Magic Mirror still worked on the next normal turn, Protection and Haste lasted a round too long, and Time Stop and mind spells took effect on the next normal turn. Both rulesets.
- (#90) Blindness and Invisibility cast on a turn followed by a hasted or time-stopped turn took effect on that extra turn, although it is still part of the round of the cast, and then ended a round early. The "eyes are covered with scales" / "disappears" line was not logged. They now take effect from the next normal turn and last three full rounds. Both rulesets.
- Spellbinder log lines used Warlocks spell names: a Missile hit read "is hit by a Magic Missile" (and "A magic missile …" when it flew off or hit a shield), and a WDDc cast without the charge read "tries to cast Clap of Lightning". They now name Missile and Lightning Bolt. Spellbinder.
- Spell descriptions: Fireball no longer says its Ice Storm interaction is not implemented, Poison names Cure Heavy Wounds (not "Cure Serious Wounds"), and Amnesia says it can be countered. Both rulesets. In Spellbinder, Permanency lists Confusion among the mind spells that block surrender.
- (#91) A normal Haste cast at a monster with a permanent Haste replaced it, so the monster's Haste ran out after three rounds. A permanent Haste now stays, as it does for wizards. Both rulesets.
- (#92) An elemental under a mind spell logged its mind-spell line once per victim. It is now logged once per attack. Both rulesets. In Spellbinder, a confused elemental hit its one random target once per would-be victim, and an elemental under Amnesia logged "wanders around aimlessly" once per victim; both now happen once.
- (#92) Haste cast at a monster logged no "speeds up!" line. Both rulesets.
- (#92) The Ice Storm log entry had no `actor_id`. Both rulesets.
- (#92) The Charm Monster line and "Ice Elemental is destroyed by a Fireball spell" had no final period. Both rulesets.
- (#93) A blind or invisible warlock's self-stab missed due to their own Blindness or Invisibility. Shields still stop it. Warlocks.
- (#93) A summon aimed at the hand of a monster summoned the same turn joined that monster's controller if it resolved after it. It now finds no master, as the summon descriptions say. Both rulesets.
- (#93) The forfeit order was accepted under any permanent mind spell, not only under those that block surrender (Paralysis, Amnesia, Charm Person; in Spellbinder also Confusion). Both rulesets.
- (#93) A wizard who surrenders on the turn all remaining opponents die now wins instead of getting a draw, as on RavenBlack; no surrender is logged. With teams, the team wins if all of that turn's surrenderers are on it; surrenders from two or more teams still give a draw, and a forfeit counts as dying. Both rulesets.
- (#94) After a mind-spell clash, the "enchantments cancel each other out" line was logged again on the hasted or time-stopped turn that followed, even if nothing new was cast at the target. Both rulesets.
- (#94) The Raise Dead "has risen from the dead" log entry had `actor_id` 0 instead of the caster. Spellbinder.
- (#95) Paralysis stopped an elemental from attacking, although the Paralysis description says elementals ignore it. Spellbinder.
- (#95) The Fear description said "has not effect" instead of "has no effect". Spellbinder.
- (#96) A live wizard hit by Raise Dead was also revived at the end of the turn: the log said "has risen from the dead", and a wizard who died that turn came back. Spellbinder.
- (#96) A wizard or monster revived by Raise Dead kept `turn_destroyed` from its death. Spellbinder.
- A clash of new mind spells at a target with a permanent mind spell no longer logs that the target regains control. Both rulesets.
- The Magic Mirror description now says that reflected effects that need orders (Paralysis, Charm Person) do not take place when the mirrored monster has no living controller. Both rulesets.

### Changed
- (#84) A wizard who surrenders on the last turn of a Disease or Poison countdown is now recorded as surrendered instead of dying of it. In Spellbinder, a later Raise Dead at that wizard now fails, as it does for any surrendered wizard. Both rulesets.
- (#84) For the turn Disease or Poison is cast, the victim's `effects` and status string now show the countdown as 7 (rounds left, counting this one). Before, it first appeared on the next turn, as 6. `affected_by_disease()` / `affected_by_poison()` stay false at 7.
- (#93) `kill_surrendered_participants` only marks the surrender; the new step `resolve_surrenders_eot` logs it. A voided surrender (the surrenderer wins) resets `is_alive`, `turn_destroyed` and `turn_surrendered`. `WarlocksMatchData` now overrides `kill_suicided_participants`.
- (#96) The heal for Raise Dead at a live target is applied in `resolve_spell_raise_dead` (before: at cast). `WarlocksSpellBook` no longer overrides `resolve_spell_finger_of_death`; it overrides the new step `check_raise_dead_finger_of_death_clash`.

## [2026.10.2] - 2026-10-31

### Breaking
- Damage types are `int` constants instead of strings: use `DefaultActor.DAMAGE_TYPE_PHYSICAL`,
  `DAMAGE_TYPE_FIRE`, `DAMAGE_TYPE_ICE` for `damage_type` in `monster_types` entries
  and actor constructors.
- Core declares the ruleset contract. `core.class_actor` has `Participant` and `Monster` base classes listing the
  attributes core relies on; a ruleset's participant and monster classes must subclass them. Methods core calls
  but a ruleset implements are `NotImplementedError` stubs in core `MatchData`, `Orders`, `SpellBook` and
  `DefaultActor` (e.g. `create_participant`, `get_name_by_id`, `check_gesture_visibility`, `parse_json_order`,
  `get_effects_template`).
- Core `get_log_string_by_log_id` no longer has its own copy of the visibility rules; it calls the ruleset's
  `check_gesture_visibility`.
- `Orders` is generic over its order class: subclass it as `Orders[YourOrder]`. `search_orders`, the `orders` list
  and the `ORDER_INVALID_*` constants now live in core.
- Spell tables are typed (`core.class_spellbook.SpellDefinition`) and need a `tags` list on every row; mindspell rows
  also need an `effect` key (the effect name, e.g. `'Paralysis'`). A spellbook provides its table by overriding
  `get_spell_definitions()` instead of assigning `spell_definitions` in `__init__`. `valid_spell_ids` is built from
  the table.
- A ruleset's `MatchData` must name its spellbook in `spellbook_class`: the mindspell effect names come from that
  spellbook's table (`MatchData.mindspell_effects`). Actors get them only through `create_participant` /
  `create_monster`; actor constructors are not part of any contract.
- `valid_gestures` is a read-only property built from the gesture dictionary; assigning it raises `AttributeError`.
- `gesture_dict_paraff` (default) and `gesture_dict_parafc` (Warlocks) are renamed `gesture_dict_paralysis`.
- `create_monster` raises `ValueError` for an unknown monster type instead of returning `None`.

### Rules
- A two-handed spell ordered by spell ID now uses both hands: it is cast once, and the other hand's order is ignored.
  Before, ordering it on both hands cast it twice, and ordering it on one hand let the other hand also
  cast a one-handed spell. If both hands order a two-handed spell, the LH order wins, as in automatic selection.
  Delay and Permanency accept either hand's ID, as they already did for automatically selected two-handed spells (#80).
- A spell whose last gesture uses both hands now always takes its target from the LH target field (orderTargetLH).
  Before, the target came from whichever hand made the rest of the pattern.
  A hypothetical two-handed summon gets the LH ID as its summoning hand (#44).

### Added
- Client contract: `docs/client-contract.md` lists what clients such as swweb may rely on, and
  `tests_core/tests_contract.py` checks it for every ruleset (#74).
- `SpellBook.valid_gestures_feared`: the gestures a participant under Fear can make, built from the Fear table.
  swweb's order form already reads this name.
- `spell_definitions` rows carry `tags` (`permanentable`, `summon`, `mindspell`, `storm`) and, for mindspells,
  `effect`. Helpers: `get_ids_spells_by_tag`, `get_effects_by_tag`, and `get_id_spell_by_code`, which raises
  `LookupError` for a code the spellbook doesn't have.
- `MatchData.require_actor` / `require_participant` / `require_monster`: lookups for actors that must exist; they
  raise `LookupError` instead of returning `None`.
- Ruleset switches as class attributes: `SPELL_TARGET_ALIVE_ONLY` (spellbook; `True` in Warlocks: spells can't
  target the dead) and `STAB_SELF_ALLOWED` (match data; `True` in Warlocks).

### Fixed
- Log entries for spells cast at nobody (`castTimeStopNobody`, `castProtectionNobody`,
  `castCureWoundsNobody`, `castLightningBoltNobody`) now carry the caster as `actor_id`,
  like all other `…Nobody` entries. Both rulesets.
- Spellbinder rules text: Confusion was listed as Maladroitness in mindspell, Permanency
  and Remove Enchantment descriptions; elemental max HP corrected to 3; elemental Fear note
  rewritten for Spellbinder.
- Spellbinder: Haste-countered log text had a stray quote (`{targetname}'s' shield`).
- Log text for a participant's POV now shows gestures of other players time-stopped
  on the same turn, matching the gesture grid (#79). Both rulesets.

### Changed
- `make_precast_target_checks` (Warlocks) accepts an optional `search_alive_only`
  argument (default `True`), as in Spellbinder.
- new `default/` package (a copy of Bartle's Spellbinder); Spellbinder classes are now thin subclasses.
- Spellbinder log text says "wizards" instead of "spellbinders" (`resultDraw`, `effectHaste`), following Bartle's wording.
- Warlocks classes are now thin subclasses of `default/`, overriding only where RavenBlack's rules differ.
- mypy now runs with no disabled error codes and no `# type: ignore` (#74).
- `get_ids_spells_permanentable`, `get_ids_summons` and the other `get_ids_spells_*` lists are derived from the
  spell table's tags and codes instead of being written out. Same lists as before in both rulesets.
- Warlocks overrides removed where the default now covers the difference through the switches above, the spell
  table, or `mindspell_effects`: `select_spells_for_stack`, `check_stabs`, `effect_paralysis`,
  `remove_enchantments`, `remove_mindspell_effects`, `affected_by_permanent_mindspell`,
  `update_effects_on_participants_eot`. Warlocks' spellbook `__init__` now goes through the default's.

## [2026.10.1] - 2026-10-27

First tagged release.

### Breaking
- Code moved to `src/spellweavers/`; old top-level packages are gone:
  `ruleset_core` → `spellweavers.core`, `ruleset_warlocks` → `spellweavers.warlocks`,
  `ruleset_spellbinder` → `spellweavers.spellbinder`,
  `common.tools_engine` → `spellweavers.tools_engine`.
- `match_process_json` moved from `tests_core.tests_engine_core` to `spellweavers.engine`.
- Engine code no longer prints (#69). `MatchData.print_match_log()` is now
  `log_match_history()` and `print_actor_statuses()` is now `log_actor_statuses()`;
  both drop the `stay_silent` argument and append lines to `MatchData.log` instead.
- `Spell.clone()` now requires the `pattern` argument (#72).

### Rules
- Mind-spell clashes now ignore spells that fizzled, e.g. because the caster
  was blinded (#73). Applies to both Warlocks and Spellbinder.

### Added
- Installable package: `pip install git+https://github.com/BioLogIn001/spellweavers-engine.git@v2026.10.1`.
- CI running pytest on Python 3.12–3.14 and mypy (#76).
- `spellweavers_rungame.py` takes command-line options
  (`-f`, `-s`, `-m`, `-p`, `-pov`, `-l`, `-silent`) (#77).

### Changed
- `tools_engine.import_name` keeps the original `ImportError` as the cause
  of the `ModuleNotFoundError` it raises (#70).
- Tests run with plain `pytest`; `spellweavers_testsuite.py` removed (#78).
- `mypy.ini` replaced by `pyproject.toml`; dev tools installable with
  `pip install --group dev` (#71).

[Unreleased]: https://github.com/BioLogIn001/spellweavers-engine/compare/v2027.1.1...HEAD
[2027.1.1]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2027.1.1
[2026.12.8]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.8
[2026.12.7]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.7
[2026.12.6]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.6
[2026.12.5]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.5
[2026.12.4]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.4
[2026.12.3]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.3
[2026.12.2]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.2
[2026.12.1]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.12.1
[2026.10.2]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.10.2
[2026.10.1]: https://github.com/BioLogIn001/spellweavers-engine/releases/tag/v2026.10.1
