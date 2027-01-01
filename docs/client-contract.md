# Client contract

What a client (such as swweb) may rely on. Everything listed here is checked for every ruleset by
`tests_core/tests_contract.py`; a change that breaks it is a **Breaking** changelog entry. Anything not
listed is internal and may change in any release.

The list starts from what swweb uses today. It grows when a client needs more, not before.

## Loading a ruleset

Clients load classes by name from the ruleset code (`Warlocks`, `Spellbinder`, …):

| What | Module | Name |
|---|---|---|
| Match data | `spellweavers.<code>.class_<code>_matchdata` | `<Code>MatchData` |
| Spellbook | `spellweavers.<code>.class_<code>_spellbook` | `<Code>SpellBook` |
| Orders | `spellweavers.<code>.class_<code>_orders` | `<Code>Orders` |
| Spell names | `spellweavers.<code>.loc_<code>_<lang>` | `<code>_spell_names_<lang>` |
| Spell descriptions | `spellweavers.<code>.loc_<code>_rules_<lang>` | `<code>_spell_descriptions_<lang>` |

`<code>` is the lower-case code (`warlocks`); `<Code>` keeps its capital (`Warlocks`).
`spellweavers.tools_engine.import_name(module, name)` does the import.

## Running a match

1. `match_data = <Code>MatchData(match_id, match_seed=seed)` (see [Random results](#random-results)),
   `spellbook = <Code>SpellBook()`, `orders = <Code>Orders()`.
2. `match_data.match_init_output(code, lang)` loads the text tables.
3. Create actors **only** through `match_data.create_participant(...)` / `create_monster(...)`, then append them to
   `participant_list` / `monster_list`. These methods give actors what the ruleset needs (e.g. `mindspell_effects`);
   constructing actor classes directly is not supported.
4. `match_data.process_match_start()`.
5. Each turn:
   - Check each order with `orders.validate_json_order`. Parse only the orders that passed, with
     `orders.parse_json_order`, and append them to `orders.orders`.
   - The engine trusts `participantID`: check that the order comes from that player before passing it on. Orders a
     player isn't entitled to give (another player's monster, a victim they didn't charm) are ignored.
   - Append at most one order per participant and turn (with several, the first counts); to let a player change an
     order, replace it in the list.
   - When `orders.check_missing_orders(match_data)` returns an empty list, call
     `match_data.process_match_turn(orders, spellbook)`.
   - After the turn, if `match_data.get_match_status_ongoing()`, call
     `match_data.set_current_turn(match_data.current_turn + 1)`: the engine does not move on by itself.
6. Read results: `match_log`, `get_log_entries_by_turn`, `get_log_string_by_log_id`, `get_status_actor_by_id`,
   `get_status_string_actor_by_id`, `turns_info`, `match_gestures`.

## Random results

Random decisions (Confusion, random targets, monster pronouns, the order of monster names) are seeded, so a match
replays with the same results. Pass a large, secret, random `match_seed` (an int, e.g. `secrets.randbits(63)`) when
creating `MatchData`, store it with the match, pass the same value every time the match data is rebuilt, and do not show
it to players until the match is over. Without a seed (`None`, the default) the engine uses its old formula, which
anyone who knows the match ID can recompute; use it only for matches created before seeds existed.

## What to show a viewer

The engine's data holds everything, hidden information included. Keep `match_log`, `get_log_entries_by_turn`,
`match_gestures`, `get_gesture`, `effects`, `states`, the orders and `match_seed` on the server. Show a viewer the
results of `get_log_string_by_log_id`, `get_gesture_filtered` / `get_gesture_history` and `get_pattern_progress` for
their `pov_id`, and the statuses (`get_status_actor_by_id`, or the status lines made from them).

- `get_log_string_by_log_id` hides gestures and cast lines the viewer can't see. Results always show, and may name the
  spell (a miss or a reflection).
- Statuses are the same for every viewer and include the banked spell.

## Order options

What to offer in an order form, read as the turn opens (match data processed up to the turn before,
`current_turn` = the open turn). The engine does not refuse other values: it ignores or replaces them during the turn.

- **Delay Effect, Permanency:** offer the order while `participant.affected_by_delay_effect(current_turn)` /
  `affected_by_permanency(current_turn)` is true. **Fire the banked spell:** while
  `participant.get_delayed_spell(current_turn)` returns a record (None: nothing banked).
- **Suicide:** while `match_data.may_commit_suicide(participant_id)` is true.
- **Gestures:** `spellbook.get_gesture_options(match_data, participant_id)` returns the gestures whose choice can
  count, as a pair of lists (left hand, right hand), or None when the participant makes no gestures this turn (dead,
  or sitting out a hasted or time-stopped turn). A list with one gesture: an effect sets the hand to it (Amnesia,
  Paralysis kept by the same caster, a repeated permanent Confusion or Charm Person; Fear applies to it). An empty
  list: the hand copies the other hand (Maladroitness, Warlocks). Otherwise `valid_gestures`, or
  `valid_gestures_feared` under Fear. Effects whose hand or gesture is not known when the turn opens (Paralysis or
  Charm Person when their caster picks, a new Confusion) leave the options as they are. No effects act on a
  time-stopped turn.
- **Paralysis, Charm Person orders:** `spellbook.get_paralysis_victims(match_data, participant_id)` /
  `get_charm_person_victims(match_data, participant_id)` list the victims whose hand the participant sets this turn,
  each mapped to a hand ID or 0. With 0, the participant picks: the hand to paralyze (`paralyzeOrders`), or the hand
  and gesture (`charmOrders`). With a hand ID, the effect repeats it and orders for that victim are ignored:
  Paralysis by the same caster as on the turn before keeps that hand (it shows the Paralysis outcome of its last
  gesture), and in Spellbinder a permanent Charm Person repeats the hand and the gesture it showed on the victim's
  last played turn. Victims the effect does not act on this turn (a time-stopped turn, or the victim or the caster
  not acting) are left out.
- **Spell targets:** nobody (0), participants and monsters from `get_ids_participants(SPELL_TARGET_ALIVE_ONLY)` /
  `get_ids_monsters(SPELL_TARGET_ALIVE_ONLY)` (the spellbook's flag: whether spells may target the dead), the hands
  in `spellbook.match_spell_pattern_monsters(match_data, pov_id)` (hands that may summon this turn, as far as the
  viewer can tell: a hidden gesture can be any gesture), and
  `spellbook.get_ids_banked_summon_targets(match_data)` (banked summons that may be fired this turn).
- **Attack orders:** an order counts if the player controls the monster when monsters attack, and control can
  change during the turn (Charm Monster, Raise Dead, a summon aimed at another participant). Offer the monsters, the
  summoning hands and the banked summon targets listed for spell targets. Attack targets: nobody (0), and
  participants, monsters, summoning hands and banked summon targets, living only while `ATTACK_TARGET_ALIVE_ONLY`
  is true (an order at a dead target sends the monster at nobody).

## Objects

**MatchData:** `DATA_HAND_ID_OFFSET`, `ATTACK_TARGET_ALIVE_ONLY`, `match_id`, `match_seed`, `current_turn`,
`match_status`, `participant_list`, `monster_list`, `match_log`, `match_gestures`, `turns_info`, `spell_names`;
`create_participant`, `create_monster`, `process_match_start`, `process_match_turn`, `set_current_turn`,
`match_init_output`, `get_match_status_ongoing`, `get_match_status_finished`, `get_ids_participants`,
`get_ids_participants_active`, `get_ids_monsters`, `get_ids_targets`, `get_participant_by_id`, `get_monster_by_id`,
`get_name_by_id`, `get_effect_name`, `get_participant_turn_active_status`, `may_commit_suicide`,
`get_status_actor_by_id`, `get_status_string_actor_by_id`, `get_text_strings_by_code`, `get_turn_info_template`,
`get_gesture`, `get_gesture_filtered`, `get_gesture_history`,
`get_log_entry_template`, `get_log_entries_by_turn`, `get_log_string_by_log_id`.

**SpellBook:** `spellbook_code`, `SPELL_TARGET_ALIVE_ONLY`, `valid_gestures`, `valid_gestures_feared`,
`valid_spell_ids`, `spell_definitions`, `match_spell_pattern_monsters`, `get_ids_banked_summon_targets`,
`get_paralysis_victims`, `get_charm_person_victims`, `get_gesture_options`, `get_pattern_progress`.

**Orders:** `orders`, `parse_json_order`, `validate_json_order`, `check_missing_orders`.
**Order** fields: `match_id`, `turn_num`, `participant_id`, `gesture_lh`, `gesture_rh`, `order_spell_lh`,
`order_spell_rh`, `order_target_lh`, `order_target_rh`, `delay_spell`, `cast_delayed_spell`, `make_spell_permanent`,
`commit_suicide`, `paralyze_orders`, `charm_orders`, `attack_orders`.

**Participant:** `id`, `player_id`, `team_id`, `hp`, `is_alive`, `lh_id`, `rh_id`, `banked_summon_id`, `effects`,
`states`, `turn_created`, `turn_destroyed`, `turn_surrendered`, `get_effects_template`, `get_states_template`,
`set_actor_id`, `set_hands_ids`, `affected_by_delay_effect`, `affected_by_permanency`, `get_delayed_spell`.
**Monster:** `id`, `monster_type`, `controller_id`, `attack_id`, `summoner_id`, `summoner_hand_id`, `hp`, `is_alive`,
`effects`, `states`, `turn_created`, `turn_destroyed`, `get_effects_template`, `get_states_template`, `set_actor_id`.

**Banked spell** (`get_delayed_spell`, `states[turn]['delayed_spell']`): a dict with `id`, `notation` (the pattern it
was cast with), `caster_id`, `orders_by_id`, `target_id`, `used_hand`, `cast_turn`, `duration`, `flags`. Plain values:
store it as JSON with the other states, and put it back unchanged. The engine makes the spell from it when it is fired.

## Data formats

- **Spell definitions** (`spell_definitions`): dicts with `id`, `priority`, `patterns`, `default_target`,
  `duration`, `code`, `tags`; mindspells also have `effect`. Spell IDs are stable keys (loc tables, orders).
- **Effects and states:** per turn, `actor.effects[turn]` / `actor.states[turn]` hold exactly the keys of
  `get_effects_template()` / `get_states_template()`. The keys differ between rulesets; store and restore them by key.
  An effect value of 9999 means permanent.
- **Log entries:** dicts with the keys of `get_log_entry_template()`. `get_log_string_by_log_id(log_id, pov_id)` returns
  the entry's line as a viewer sees it on the entry's own turn, `''` if it is hidden from them.
- **Statuses:** `get_status_actor_by_id(actor_id, turn_num=None)` returns a participant's or monster's status as a dict,
  ready for JSON, or None if there is no such actor. `turn_num` selects the effects and the banked spell; without it,
  those of the current turn. The rest is always as it is now. The keys are the same for every actor:
  - `id`, `name` (a monster's in the language of `match_init_output`), `hp`, `is_alive`;
  - `has_surrendered`: true for a participant who is out of the match by surrender (`is_alive` is then false);
  - `effects`: the effects in force, as effect code: turns left (9999: permanent). `get_effect_name(code)` returns an
    effect's name;
  - `delayed_spell_id`: the ID of the spell a participant has banked, or None;
  - `controller_id`, `attack_id`: a monster's controller and its attack target (0: nobody), for `get_name_by_id`. Both are
    None for a participant and for a monster nobody controls, such as an elemental.
- **Status lines:** `get_status_string_actor_by_id(actor_id, turn_num=None)` returns the same status as a line of text in
  the match's language, `''` if there is no such actor.
- **Target IDs** (`get_ids_targets`): participants, their hands (`lh_id`, `rh_id`: participant ID x
  `DATA_HAND_ID_OFFSET` + 1 or + 2), their banked summons (`banked_summon_id`: + 4), and monsters. A hand ID reaches
  the monster that hand summons this turn; a banked summon ID reaches the monster the participant's banked summon
  spell (Delay Effect) makes this turn; with no such monster, nobody. A spell banked at either holds that monster's
  ID, or 0, as its `target_id` once the turn's spells are cast. A monster's `summoner_hand_id` is the hand ID it was
  summoned with, or its summoner's `banked_summon_id` for a fired banked summon. At most 9 participants, with IDs
  from 1: a tenth one's hand IDs would be monster IDs (from 101).
- **Gestures** (hand 1 = left, 2 = right): `get_gesture(participant_id, turn, hand)` returns the gesture as made, `''`
  if none. `get_gesture_filtered(participant_id, turn, hand, respect_antispell=True, respect_spaces=False, pov_id=-1)`
  returns it as a viewer sees it: `pov_id` -1 sees everything, 0 is the common view, a participant ID is that wizard's
  view; a hidden gesture is `?`; with `respect_antispell`, an antispelled turn (`states[turn]['antispelled']`) reads
  `-`. `get_gesture_history` joins `get_gesture_filtered` over all turns with `respect_antispell` always on. Rulesets
  differ in which reading their rules use: where Paralysis or Amnesia (and in Spellbinder a permanent Charm Person)
  read the previous turn's gesture, Spellbinder reads the real one (`respect_antispell=False`) and Warlocks reads `-`
  (`respect_antispell=True`).
- **Pattern progress:** `spellbook.get_pattern_progress(match_data, participant_id, pov_id)` returns the patterns each
  hand of a participant has started, as the viewer sees it: a pair of lists (left hand, right hand), ready for JSON. A
  pattern is started if the hand's last gestures are its first ones and at least one gesture is still to come. Each
  started pattern is a dict, in the order of the spell table:
  - `id`, `notation`: the spell ID and the pattern, as in `spell_definitions`. A lowercase gesture is made with both
    hands, so its length is the number of gestures the hand makes;
  - `gestures_made`: how many of the pattern's first gestures the hand has just made (the most that fit);
  - `gestures_hidden`: how many of those the viewer can't see. A hidden gesture can be any gesture, so it always fits:
    after one hidden gesture nearly every pattern is started. What to show is up to the client.

  Patterns not started are left out. An Anti-Spell starts the hands afresh; turns without gestures (another
  participant's hasted or time-stopped turn) don't count. Both lists are empty for a dead participant.
- **Orders JSON:** the keys `parse_json_order` reads (`matchID`, `turnNum`, `participantID`, `gestureLH`, …). IDs are
  integers; the yes/no fields (`castDelayedSpell`, `commitSuicide`, `paralyzeOrders` values) take 1 or `true`.

## Not in the contract

Everything else, including actor constructors, `require_*` lookups, `get_ids_spells_*`, and core's
`NotImplementedError` stubs (those are the contract for *ruleset* authors, a separate audience).

`spellweavers.engine.match_process_json` plays a match from a JSON file. It is a working example and a test tool, not
part of the contract.
