import os

from spellweavers.engine import match_process_json


def run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id):
    """Prepare test runs."""
    print('Testing', match_json_filename)

    spellbook_code = available_spellbooks[match_spellbook]['code']

    match_data = match_process_json(match_id,
                                    spellbook_code,
                                    match_players_init,
                                    match_json_filename)

    match_data.match_init_output(spellbook_code, lang_code)

    # Every logged str_code must have a loc string, or the line silently vanishes from the log
    missing = {e['str_code'] for e in match_data.match_log} - match_data.text_strings.keys()
    assert not missing, f'{spellbook_code} str_codes missing from loc: {sorted(missing)}'

    match_data.log_match_history(def_pov_id)
    match_data.log_actor_statuses(def_pov_id)

    if stay_silent is False: 
        for ss in match_data.log:
            print(ss)

    return match_data


def test_good_template(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_core', 'test_good_template.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_bad_template(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_core', 'test_bad_template.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    assert (match_data.get_gesture_filtered(1, 1, 1) == '-')
    assert (match_data.get_gesture_filtered(1, 1, 2) == '-')


def test_hand_ids_and_names(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """Hand IDs are the owner's ID x DATA_HAND_ID_OFFSET + 1 (LH) or + 2 (RH), the banked summon ID + 4; all are targets,
    and clients name them with get_name_by_id."""
    match_json_filename = os.path.join('tests_core', 'test_good_template.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    assert (p1.lh_id == 11)
    assert (p1.rh_id == 12)
    assert (p1.banked_summon_id == 14)
    assert (match_data.get_name_by_id(11, search_hands=True) == 'TestWarlock LH')
    assert (match_data.get_name_by_id(12, search_hands=True) == 'TestWarlock RH')
    assert (match_data.get_name_by_id(14, search_hands=True) == 'TestWarlock banked summon')
    assert (match_data.get_name_by_id(21, search_hands=True) == 'TestFoe LH')
    assert (match_data.get_name_by_id(22, search_hands=True) == 'TestFoe RH')
    assert (match_data.get_name_by_id(24, search_hands=True) == 'TestFoe banked summon')
    assert ({11, 12, 14, 21, 22, 24} <= set(match_data.get_ids_targets()))
