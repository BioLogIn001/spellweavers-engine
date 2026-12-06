"""Seeded random decisions (match_seed, see MatchData.get_rng). Matches without a seed are covered by every other test."""
import os

from spellweavers.engine import match_process_json


def run_seeded(match_json_filename, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code,
               def_pov_id, match_seed):
    spellbook_code = available_spellbooks[match_spellbook]['code']
    match_data = match_process_json(match_id, spellbook_code, match_players_init, match_json_filename, match_seed)
    match_data.match_init_output(spellbook_code, lang_code)
    match_data.log_match_history(def_pov_id)
    match_data.log_actor_statuses(def_pov_id)
    return match_data


def test_seed_same_seed_same_match(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code,
                                   def_pov_id):
    """The same seed gives the same match: a client rebuilding match data must get the results it stored."""
    # Confusion (random hand and gesture), a summon (pronouns, names, random opponent)
    for name in ('test_spell_18_confusion_A_deftarget.json', 'test_spell_04_summongoblin_A_deftarget.json'):
        match_json_filename = os.path.join('tests_spellbinder', name)
        runs = [run_seeded(match_json_filename, available_spellbooks, match_spellbook, match_id, match_players_init,
                           lang_code, def_pov_id, 987654321) for _ in range(2)]
        assert runs[0].log == runs[1].log
        assert runs[0].match_log == runs[1].match_log


def test_seed_changes_confusion(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code,
                                def_pov_id):
    """Different seeds give different Confusion results: a seed that is passed but ignored keeps them predictable."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_A_deftarget.json')
    outcomes = set()
    for match_seed in range(1, 11):
        match_data = run_seeded(match_json_filename, available_spellbooks, match_spellbook, match_id,
                                match_players_init, lang_code, def_pov_id, match_seed)
        outcomes.add((match_data.get_gesture_last(2, 1), match_data.get_gesture_last(2, 2)))
    assert len(outcomes) > 1
