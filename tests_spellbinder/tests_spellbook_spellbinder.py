import os

import pytest

from tests_core.players_init import PLAYERS_3, PLAYERS_4
from tests_core.tests_engine_core import run_test

# Dispel Magic

def test_spell_01_dispelmagic_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


def test_spell_01_dispelmagic_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


def test_spell_01_dispelmagic_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


def test_spell_01_dispelmagic_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


def test_spell_01_dispelmagic_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)
    # Dispel Magic at TestFoe's LH (21) on turn 10: the cast line names the hand owner and the hand (1 = LH)
    log_cast = [e for e in match_data.match_log
                if e['str_code'] == 'castGenericHand' and e['turn_num'] == 10 and e['actor_id'] == 1]
    assert (len(log_cast) == 1)
    assert (log_cast[0]['target_id'] == 2)
    assert (log_cast[0]['hand_type'] == 1)


def test_spell_01_dispelmagic_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


def test_spell_01_dispelmagic_F_remove_bug(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_F_remove_bug.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_01_dispelmagic_H_visibility(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_H_visibility.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    spaced_gesture_history = 1
    participant_id = 1
    pov_id = 2
    hand_id = 1
    lh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    hand_id = 2
    rh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    assert (lh_gestures[6] == '?')
    assert (rh_gestures[6] == '?')
    assert (lh_gestures[7] == '?')
    assert (rh_gestures[7] == '?')
    assert (lh_gestures[8] == '?')
    assert (rh_gestures[8] == '?')
    assert (lh_gestures[10] == '?')
    assert (rh_gestures[10] == '?')
    assert (lh_gestures[11] != '?')
    assert (rh_gestures[11] != '?')
    participant_id = 2
    pov_id = 1
    hand_id = 1
    lh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    hand_id = 2
    rh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    assert (lh_gestures[6] == '?')
    assert (rh_gestures[6] == '?')
    assert (lh_gestures[7] == '?')
    assert (rh_gestures[7] == '?')
    assert (lh_gestures[8] == '?')
    assert (rh_gestures[8] == '?')
    assert (lh_gestures[9] != '?')
    assert (rh_gestures[9] != '?')
    # Viewer 0 sees both hands of P1 as WS???S?F. A hidden gesture can be any gesture, and is counted
    progress = match_data.spellbook_class().get_pattern_progress(match_data, 1, 0)
    assert (progress[0] == progress[1])
    assert (progress[0][0] == {'id': 4, 'notation': 'SFW', 'gestures_made': 2, 'gestures_hidden': 1})
    assert ([(p['notation'], p['gestures_made'], p['gestures_hidden']) for p in progress[0]] == [
        ('SFW', 2, 1), ('FPSFW', 1, 0), ('WFPSFW', 2, 1), ('SSFP', 3, 1), ('FFF', 2, 1), ('DSFFFc', 4, 2), ('DFW', 2, 1),
        ('DFPW', 2, 1), ('SPFPSDW', 3, 1), ('WFP', 2, 1), ('FSSDD', 1, 0), ('DFFDD', 2, 1)])


def test_spell_01_dispelmagic_I_banked(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_I_banked.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_01_dispelmagic_J_bank(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_J_bank.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_01_dispelmagic_K_col(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_K_col.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)
    # P1 clapped with both hands, which starts the same patterns on each hand; the WDDc just made is not listed
    for progress in match_data.spellbook_class().get_pattern_progress(match_data, 1, -1):
        assert ([(p['notation'], p['gestures_made']) for p in progress] == [('cDPW', 1), ('cw', 1), ('cSWWS', 1), ('cSWWS', 1)])


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_01_dispelmagic_L_mindclash(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_01_dispelmagic_L_mindclash.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    log_clash = [e for e in match_data.match_log
                    if e['str_code'] == 'effectMindSpellCancel' and e['turn_num'] == 9]
    assert (len(log_clash) == 0)


# CounterSpell


def test_spell_02_counterspell_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_02_counterspell_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_02_counterspell_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_02_counterspell_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_02_counterspell_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.is_alive == 1)


def test_spell_02_counterspell_J_pattern(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_J_pattern.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_02_counterspell_K_monster_hasted(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_02_counterspell_K_monster_hasted.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 9)
    assert (p2.hp == 15)
    assert (m1.is_alive == 1)

# Magic Mirror


def test_spell_03_magicmirror_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_03_magicmirror_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_03_magicmirror_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_03_magicmirror_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_03_magicmirror_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)
    assert (m1.is_alive == 1)


def test_spell_03_magicmirror_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_03_magicmirror_I_double(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_I_double.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.effects[10]['MagicMirror'] == 1)
    assert (p2.effects[10]['MagicMirror'] == 0)


def test_spell_03_magicmirror_J_infinite_missile(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_J_infinite_missile.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    log_miss = [e for e in match_data.match_log
                if e['str_code'] == 'castReflectedInfinite' and e['turn_num'] == 10]
    assert (len(log_miss) == 1)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_03_magicmirror_K_infinite_summon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_K_infinite_summon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1 is None)


def test_spell_03_magicmirror_L_miss_blind(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_L_miss_blind.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    log_miss = [e for e in match_data.match_log
                if e['str_code'] == 'castReflectedBlindness' and e['turn_num'] == 8]
    assert (len(log_miss) == 1)


def test_spell_03_magicmirror_M_miss_invis(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_M_miss_invis.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    log_miss = [e for e in match_data.match_log
                if e['str_code'] == 'castReflectedInvisibility' and e['turn_num'] == 6]
    assert (len(log_miss) == 1)


def test_spell_03_magicmirror_N_monster_hasted(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_N_monster_hasted.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 11)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


def test_spell_03_magicmirror_O_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_O_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_03_magicmirror_P_monster_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_03_magicmirror_P_monster_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.turn_destroyed == 6)
    assert (p2.hp == 15)

# Raise Dead


def test_spell_41_raisedead_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 15)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    # Raise Dead resolves before the summon, so the new monster isn't there yet
    assert ('castRaiseDeadNobody' in [e['str_code'] for e in match_data.match_log])


def test_spell_41_raisedead_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (m1.hp == 2)
    assert (m1.is_alive == 1)

def test_spell_41_raisedead_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_J_fod(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_J_fod.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    # Raise Dead and Finger of Death at the same live target cancel each other: no death, and no heal
    assert (p1.hp == 9)
    assert (p2.hp == 10)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_41_raisedead_K_dead_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_K_dead_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(102)
    assert (p1.hp == 10)
    assert (p2.hp == 9)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (m1.hp == 1)
    assert (m1.is_alive == 1)
    assert (m1.turn_destroyed == -1)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_41_raisedead_L_dead_participant(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_L_dead_participant.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    p3 = match_data.get_participant_by_id(3)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p3.hp == 15)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p3.is_alive == 1)
    assert (p3.turn_destroyed == -1)
    log_risen = [e for e in match_data.match_log if e['str_code'] == 'castRaiseDeadActorRisen' and e['target_id'] == 3]
    assert (len(log_risen) == 1 and log_risen[0]['actor_id'] == 1)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_41_raisedead_M_surrendered_participant(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_M_surrendered_participant.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    p3 = match_data.get_participant_by_id(3, search_alive_only=False)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p3.hp == 9)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p3.is_alive == 0)


def test_spell_41_raisedead_N_alive_keeps_effects(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_N_alive_keeps_effects.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    # Raise Dead at a live target on turn 10 heals 5 HP (9 -> 14) like a Cure; the Protection cast at it the same turn stays
    assert (p1.hp == 14)
    assert (p1.effects[11]['Protection'] > 0)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_41_raisedead_O_alive_disease(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_41_raisedead_O_alive_disease.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, search_alive_only=False)
    # Raise Dead at a live target on the last turn of its Disease does not cure it, and does not revive it after it dies
    assert (p2.is_alive == 0)


# Summon Goblin, Ogre, Troll, Giant


def test_spell_04_summongoblin_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 1)
    assert (m1.hp == 1)
    assert (m1.controller_id == 1)


def test_spell_04_summongoblin_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_04_summongoblin_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 1)
    assert (m1.hp == 1)
    assert (m1.controller_id == 1)


def test_spell_04_summongoblin_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 1)
    assert (m1.hp == 1)
    assert (m1.controller_id == 2)


def test_spell_04_summongoblin_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (m2.is_alive == 1)
    assert (m2.monster_type == 1)
    assert (m2.hp == 1)
    assert (m2.controller_id == 1)


def test_spell_04_summongoblin_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_04_summongoblin_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 1)
    assert (m1.hp == 1)
    assert (m1.controller_id == 1)
    assert (m1.summoner_id == 1)
    assert (m1.summoner_hand_id == 11)


def test_spell_04_summongoblin_J_at_elem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_04_summongoblin_J_at_elem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 6)
    assert (p2.hp == 6)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m2.is_alive == 0)
    assert (m2.monster_type == 1)


def test_spell_05_summonogre_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_05_summonogre_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 2)
    assert (m1.hp == 2)
    assert (m1.controller_id == 1)


def test_spell_05_summonogre_B_fresh_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_05_summonogre_B_fresh_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # P2's Ogre aimed at the hand of P1's goblin summoned this turn finds no master (same as casting it at nobody)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (len(match_data.monster_list) == 1)
    assert (m1.monster_type == 1)
    assert (m1.controller_id == 1)
    assert ('castSummonMonsterNobody' in [e['str_code'] for e in match_data.match_log])


def test_spell_06_summontroll_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_06_summontroll_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 3)
    assert (m1.hp == 3)
    assert (m1.controller_id == 1)


def test_spell_07_summongiant_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_07_summongiant_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 11)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 4)
    assert (m1.hp == 4)
    assert (m1.controller_id == 1)

# Summon Fire Elemental and Ice Elemental


def test_spell_08_fireelemental_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m1.hp == 3)
    # Nobody controls an elemental, and it has no single target
    status = match_data.get_status_actor_by_id(101)
    assert (status['controller_id'] is None)
    assert (status['attack_id'] is None)


def test_spell_08_fireelemental_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m1.hp == 3)


def test_spell_08_fireelemental_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m1.hp == 3)


def test_spell_08_fireelemental_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m1.hp == 3)


def test_spell_08_fireelemental_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 0)
    assert (m1.hp == -2)
    assert (m2.is_alive == 1)
    assert (m2.monster_type == 5)
    assert (m2.hp == 3)


def test_spell_08_fireelemental_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 15)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m1.hp == 3)


def test_spell_08_fireelemental_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 5)
    assert (m1.hp == 3)


def test_spell_08_fireelemental_J_merge(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_J_merge.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)
    assert (m1.turn_destroyed == 10)
    assert (m1.monster_type == 5)
    assert (m2.is_alive == 1)
    assert (m2.monster_type == 5)

def test_spell_08_fireelemental_K_fear_log(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_K_fear_log.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    # Fear at the elemental on turn 6: no effect, logged once (not once per victim), and both wizards are burnt
    log_fear = [e for e in match_data.match_log
                if e['str_code'] == 'effectFear3' and e['turn_num'] == 6]
    assert (len(log_fear) == 1)
    assert (p1.hp == 9)
    assert (p2.hp == 9)


def test_spell_08_fireelemental_L_confusion(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_L_confusion.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    # Confusion at the elemental on turn 6: elementals ignore it, logged once, and both wizards are burnt
    log_ignored = [e for e in match_data.match_log
                   if e['str_code'] == 'effectMindSpellElemental' and e['turn_num'] == 6]
    assert (len(log_ignored) == 1)
    assert (p1.hp == 9)
    assert (p2.hp == 9)


def test_spell_08_fireelemental_M_paralysis(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_M_paralysis.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    # Paralysis at the elemental on turn 6: elementals ignore it, and both wizards are burnt
    assert (p1.hp == 9)
    assert (p2.hp == 9)


def test_spell_08_fireelemental_N_amnesia(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_08_fireelemental_N_amnesia.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    # Amnesia at the elemental on turn 6: elementals ignore it (it attacked everyone last turn), and both wizards are burnt
    assert (p1.hp == 9)
    assert (p2.hp == 12)


def test_spell_09_iceelemental_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_09_iceelemental_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)
    assert (m1.monster_type == 6)
    assert (m1.hp == 3)


def test_spell_09_iceelemental_J_merge(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_09_iceelemental_J_merge.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)
    assert (m1.turn_destroyed == 10)
    assert (m1.monster_type == 6)
    assert (m2.is_alive == 1)
    assert (m2.monster_type == 6)

# Haste


def test_spell_10_haste_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 12)
    assert (p2.hp == 9)


def test_spell_10_haste_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 9)
    assert (p2.hp == 9)


def test_spell_10_haste_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 12)
    assert (p2.hp == 9)


def test_spell_10_haste_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 9)
    assert (p2.hp == 12)


def test_spell_10_haste_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 9)
    assert (p2.hp == 9)


def test_spell_10_haste_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == -1)
    assert (p2.hp == 9)
    assert (p1.is_alive == 0)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.is_alive == 1)


def test_spell_10_haste_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 0)
    assert (p2.is_alive == 0)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.is_alive == 1)
    # Haste at the goblin on turn 6 logs "speeds up!" for the monster, as it does for a wizard
    log_haste = [e for e in match_data.match_log
                 if e['str_code'] == 'castHasteResolved' and e['turn_num'] == 6 and e['target_id'] == 101]
    assert (len(log_haste) == 1)


def test_spell_10_haste_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 9)
    assert (p2.hp == 9)


def test_spell_10_haste_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 12)
    assert (p2.hp == 9)


def test_spell_10_haste_J_mindspells(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_J_mindspells.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 12)


def test_spell_10_haste_K_paralysis(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_K_paralysis.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    assert (p2.states[12]['paralyzed_by_id'] == 1)
    assert (p2.states[12]['paralyzed_hand_id'] == 21)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p2gLH == 'P')
    assert (p2gRH == 'W')


def test_spell_10_haste_L_charmperson(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_L_charmperson.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    assert (p2.states[12]['charmed_by_id'] == 1)
    assert (p2.states[12]['charmed_hand_id'] == 21)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p2gLH == 'D')
    assert (p2gRH == '-')


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_10_haste_M_amnesia(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_M_amnesia.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    p2gLH = match_data.get_gesture_filtered(2, 8, 1)
    p2gRH = match_data.get_gesture_filtered(2, 8, 2)
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')
    # A wizard who does not act on a hasted turn gets no mind-spell lines
    log_amn = [e for e in match_data.match_log
                if e['str_code'] == 'effectAmnesia1' and e['turn_num'] == 7]
    assert (len(log_amn) == 0)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_10_haste_N_para_transfer(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_N_para_transfer.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    assert (p2.states[8]['paralyzed_by_id'] == 1)
    assert (p2.states[8]['paralyzed_hand_id'] == 21)
    p2gLH = match_data.get_gesture_filtered(2, 8, 1)
    p2gRH = match_data.get_gesture_filtered(2, 8, 2)
    assert (p2gLH == 'P')
    assert (p2gRH == 'W')


def test_spell_10_haste_O_perm_confusion(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_O_perm_confusion.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    assert (p2.states[15]['confused_hand_id'] == p2.states[13]['confused_hand_id'])
    assert (p2.states[17]['confused_hand_id'] == p2.states[13]['confused_hand_id'])
    assert (match_data.get_gesture_filtered(2, 15, 1) == match_data.get_gesture_filtered(2, 13, 1))
    assert (match_data.get_gesture_filtered(2, 17, 1) == match_data.get_gesture_filtered(2, 13, 1))
    assert (match_data.get_gesture_filtered(2, 15, 2) == 'W')
    assert (match_data.get_gesture_filtered(2, 17, 2) == 'W')
    # The Confusion log names the hand that was actually confused
    log_conf = [e for e in match_data.match_log
                if e['str_code'] == 'effectConfusion1' and e['turn_num'] == 9 and e['actor_id'] == 2]
    assert (len(log_conf) == 1)
    assert (log_conf[0]['hand_type'] == p2.states[9]['confused_hand_id'])
    # Turn 18 is hasted for TestWarlock only: TestFoe makes no gestures
    spellbook = match_data.spellbook_class()
    assert (p2.id not in match_data.get_ids_participants_active())
    assert (spellbook.get_gesture_options(match_data, p2.id) is None)


def test_spell_10_haste_P_monster_hasted(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_P_monster_hasted.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101)
    assert (p1.hp == 15)
    assert (p2.hp == 12)
    assert (m1.is_alive == 1)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_10_haste_Q_monster_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_Q_monster_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    assert (p1.hp == 5)


def test_spell_10_haste_R_permanent_override(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_R_permanent_override.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.affected_by_haste_permanent(10) is True)
    # A controlled monster's status, and the line made from it
    assert (match_data.get_status_actor_by_id(101) == {
        'id': 101, 'name': 'Bearded Goblin', 'hp': 1, 'is_alive': True, 'has_surrendered': False, 'effects': {'Haste': 9999},
        'delayed_spell_id': None, 'controller_id': 1, 'attack_id': 2})
    assert (match_data.get_status_string_actor_by_id(101)
            == 'Name: Bearded Goblin, HP: 1, Controlled by: TestWarlock, Attacking: TestFoe, Haste: permanent')


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_10_haste_S_mindclash_log(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_S_mindclash_log.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    log_clash = [e for e in match_data.match_log
                if e['str_code'] == 'effectMindSpellCancel' and e['turn_num'] == 6]
    assert (len(log_clash) == 1)
    log_clash = [e for e in match_data.match_log
                if e['str_code'] == 'effectMindSpellCancel' and e['turn_num'] == 7]
    assert (len(log_clash) == 0)


def test_spell_10_haste_T_foe_long_spell(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_10_haste_T_foe_long_spell.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # P1's hasted turns 9 and 11 fall between P2's gestures for Finger of Death (turns 8-17) and don't break it
    assert (match_data.get_gesture(2, 9, 1) == '')
    assert (match_data.get_gesture(2, 11, 1) == '')
    p1 = match_data.get_participant_by_id(1, 0)
    assert (p1.is_alive == 0)
    assert (p1.turn_destroyed == 17)


# Time Stop


def test_spell_11_timestop_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p1.effects[10]['TimeStop'] == 1)
    assert (p2.effects[10]['TimeStop'] == 0)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_11_timestop_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 0)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_11_timestop_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p1.effects[10]['TimeStop'] == 1)
    assert (p2.effects[10]['TimeStop'] == 0)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_11_timestop_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 1)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_11_timestop_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 0)


def test_spell_11_timestop_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) > 0)
    # P2's last gestures are C/-: half a clap starts no pattern
    assert (match_data.spellbook_class().get_pattern_progress(match_data, 2, -1) == ([], []))


def test_spell_11_timestop_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) > 0)


def test_spell_11_timestop_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 0)


def test_spell_11_timestop_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p2.effects[9]['MagicMirror'] == 1)
    assert (p1.effects[10]['TimeStop'] == 1)
    assert (p2.effects[10]['TimeStop'] == 0)


def test_spell_11_timestop_J_pattern(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_J_pattern.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.effects[10]['TimeStop'] == 0)
    assert (p2.effects[10]['TimeStop'] == 0)


@pytest.mark.parametrize("def_pov_id, foe_visible", [(1, True), (0, False)])
def test_spell_11_timestop_K_double(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent, foe_visible):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_K_double.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # Both players are timestopped on turn 10: each sees the other's gestures, outsiders (POV 0) see neither
    assert (('TestFoe stabs with their left hand.' in match_data.log) == foe_visible)
    assert (('TestFoe proffers the palm of their right hand.' in match_data.log) == foe_visible)


def test_spell_11_timestop_M_onehand_clap(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_M_onehand_clap.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p2.affected_by_pshield(match_data.current_turn) > 0)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_11_timestop_N_monster_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_N_monster_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    assert (p1.hp == 9)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_11_timestop_O_mindclash_log(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_O_mindclash_log.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    log_clash = [e for e in match_data.match_log
                if e['str_code'] == 'effectMindSpellCancel' and e['turn_num'] == 6]
    assert (len(log_clash) == 1)
    log_clash = [e for e in match_data.match_log
                if e['str_code'] == 'effectMindSpellCancel' and e['turn_num'] == 7]
    assert (len(log_clash) == 0)


def test_spell_11_timestop_P_permfear(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """No effects act on a time-stopped turn, so its gesture options are free (get_gesture_options).

    TestFoe is under permanent Fear from turn 9 (permanency L_fear); TestWarlock casts Time Stop at TestFoe on turn 15.
    """
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_11_timestop_P_permfear.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    spellbook = match_data.spellbook_class()
    # Turn 16 is time-stopped for TestFoe only, still under permanent Fear
    assert (match_data.current_turn == 16)
    assert (match_data.is_current_turn_timestopped())
    assert (p2.affected_by_fear_permanent(match_data.current_turn) == 1)
    # TestFoe's hands are free; TestWarlock makes no gestures
    assert (spellbook.get_gesture_options(match_data, p2.id) == (spellbook.valid_gestures, spellbook.valid_gestures))
    assert (spellbook.get_gesture_options(match_data, p1.id) is None)

# Protection


def test_spell_12_protection_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_12_protection_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_12_protection_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_12_protection_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) == 1)


def test_spell_12_protection_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)
    # Protection at TestWarlock's own RH (12) on turn 10: the cast line names the hand owner and the hand (2 = RH)
    log_cast = [e for e in match_data.match_log
                if e['str_code'] == 'castGenericHand' and e['turn_num'] == 10 and e['actor_id'] == 1]
    assert (len(log_cast) == 1)
    assert (log_cast[0]['target_id'] == 1)
    assert (log_cast[0]['hand_type'] == 2)


def test_spell_12_protection_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)
    assert (m1.affected_by_pshield(match_data.current_turn) == 1)


def test_spell_12_protection_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)
    assert (m1.affected_by_pshield(match_data.current_turn) == 1)


def test_spell_12_protection_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 0)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_12_protection_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_12_protection_J_monster_hasted(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_J_monster_hasted.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 9)
    assert (p2.hp == 15)
    assert (m1.is_alive == 0)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_12_protection_K_monster_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_K_monster_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.turn_destroyed == 8)
    assert (p1.hp == 10)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_12_protection_L_monster_before_timestop(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_12_protection_L_monster_before_timestop.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.turn_destroyed == 8)
    assert (p1.hp == 10)

# Resist Heat


def test_spell_13_resistheat_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_13_resistheat_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_13_resistheat_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_13_resistheat_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_13_resistheat_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_13_resistheat_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (m1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_13_resistheat_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (m1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_13_resistheat_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_13_resistheat_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_13_resistheat_J_fireelem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_13_resistheat_J_fireelem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (m2.is_alive == 0)

# Resist Cold


def test_spell_14_resistcold_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)


def test_spell_14_resistcold_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)


def test_spell_14_resistcold_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)


def test_spell_14_resistcold_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 1)


def test_spell_14_resistcold_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)


def test_spell_14_resistcold_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (m1.affected_by_resist_cold_permanent(match_data.current_turn) == 1)


def test_spell_14_resistcold_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (m1.affected_by_resist_cold_permanent(match_data.current_turn) == 1)


def test_spell_14_resistcold_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)


def test_spell_14_resistcold_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)


def test_spell_14_resistcold_J_iceelem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_14_resistcold_J_iceelem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p1.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_cold_permanent(match_data.current_turn) == 0)
    assert (m2.is_alive == 0)

# Paralysis


def test_spell_15_paralysis_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_15_paralysis_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_15_paralysis_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'P')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_15_paralysis_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'P')
    assert (p2gRH == 'W')
    # TestWarlock's Paralysis, cast again on turn 10, keeps TestFoe's left hand on turn 11
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_paralysis_victims(match_data, 1) == {2: 21})
    # So TestFoe's left hand shows the Paralysis outcome of its last gesture P; the right hand is free
    assert (spellbook.get_gesture_options(match_data, 2) == (['P'], spellbook.valid_gestures))


def test_spell_15_paralysis_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')
    # TestWarlock's Paralysis (cast at TestFoe on turn 10) acts on turn 11 for the first time: TestWarlock picks the hand
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_paralysis_victims(match_data, 1) == {2: 0})
    # TestFoe paralyzes nobody
    assert (spellbook.get_paralysis_victims(match_data, 2) == {})


def test_spell_15_paralysis_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_15_paralysis_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_15_paralysis_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_15_paralysis_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_15_paralysis_J_monster_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_J_monster_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    assert (p1.hp == 7)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_15_paralysis_K_monster_hasted(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_15_paralysis_K_monster_hasted.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    assert (p1.hp == 9)

# Amnesia


def test_spell_16_amnesia_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == 'S')


def test_spell_16_amnesia_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_16_amnesia_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'P')
    assert (p1gRH == 'S')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_16_amnesia_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == 'S')


def test_spell_16_amnesia_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_16_amnesia_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    # Hands that may complete a summon next turn, for a viewer who sees everything (-1)
    assert (match_data.spellbook_class().match_spell_pattern_monsters(match_data, -1) == [12, 22])


def test_spell_16_amnesia_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_16_amnesia_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_16_amnesia_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_16_amnesia_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'P')
    assert (p1gRH == 'S')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')

# Fear


def test_spell_17_fear_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_17_fear_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_17_fear_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_17_fear_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_17_fear_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_17_fear_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_17_fear_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_17_fear_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')


def test_spell_17_fear_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_17_fear_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'F')
    assert (p2gRH == 'F')

# Confusion


def test_spell_18_confusion_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == '-')


def test_spell_18_confusion_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == '-')
    assert (p2gRH == '-')


def test_spell_18_confusion_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'C')
    assert (p2gLH == '-')
    assert (p2gRH == '-')
    # P1's last gestures are S/C: half a clap starts no pattern on the right hand either
    assert (match_data.spellbook_class().get_pattern_progress(match_data, 1, -1)[1] == [])


def test_spell_18_confusion_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == '-')


def test_spell_18_confusion_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == 'W')


def test_spell_18_confusion_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == 'W')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_18_confusion_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == 'W')
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_18_confusion_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'F')
    assert (p2gLH == 'S')
    assert (p2gRH == 'W')


def test_spell_18_confusion_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_18_confusion_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'S')
    assert (p1gRH == 'C')
    assert (p2gLH == 'S')
    assert (p2gRH == 'W')

# Charm Monster


def test_spell_19_charmmonster_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castCharmMonsterWrongTargetType', 1, 1) in codes


def test_spell_19_charmmonster_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castMindSpellNobody', 1, 0) in codes


def test_spell_19_charmmonster_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castCharmMonsterWrongTargetType', 1, 1) in codes


def test_spell_19_charmmonster_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castCharmMonsterWrongTargetType', 1, 2) in codes


def test_spell_19_charmmonster_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castGenericHand', 1, 2) in codes
    assert ('castMindSpellNobody', 1, 0) in codes


def test_spell_19_charmmonster_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.controller_id == 1)


def test_spell_19_charmmonster_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.controller_id == 1)


def test_spell_19_charmmonster_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castMindSpellCountered', 1, 2) in codes


def test_spell_19_charmmonster_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    codes = [(e['str_code'], e['actor_id'], e['target_id']) for e in match_data.match_log if e['turn_num'] == 10]
    assert ('castReflected', 1, 2) in codes
    assert ('castCharmMonsterWrongTargetType', 2, 1) in codes


def test_spell_19_charmmonster_J_clash(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_19_charmmonster_J_clash.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.controller_id == 2)

# Charm Person


def test_spell_20_charmperson_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == '-')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == '-')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == '-')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_J_samegestures(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_J_samegestures.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'W')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_20_charmperson_K_noorder(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """With no charm order for the victim, the charmer is taken to have chosen no gesture for the right hand; a
    permanent Charm Person then repeats that hand.

    TestWarlock's permanent Charm Person on TestFoe acts from turn 9; TestWarlock gives no charm order on turn 9.
    TestFoe orders W/W every turn.
    """
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_20_charmperson_K_noorder.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    # Turn 9: the right hand is charmed into no gesture
    assert (p2.states[9]['charmed_hand_id'] == p2.rh_id)
    assert (match_data.get_gesture(p2.id, 9, 1) == 'W')
    assert (match_data.get_gesture(p2.id, 9, 2) == '-')
    # Turns 10-11: the permanent charm repeats the right hand, whatever TestWarlock orders
    assert (match_data.get_gesture(p2.id, 10, 1) == 'W')
    assert (match_data.get_gesture(p2.id, 10, 2) == '-')
    assert (match_data.get_gesture(p2.id, 11, 1) == 'W')
    assert (match_data.get_gesture(p2.id, 11, 2) == '-')
    # Turn 12 opens with the right hand repeated
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_charm_person_victims(match_data, 1) == {2: 22})
    # So TestFoe's right hand repeats its last gesture '-'; the left hand is free
    assert (spellbook.get_gesture_options(match_data, p2.id) == (spellbook.valid_gestures, ['-']))

# Disease


def test_spell_21_disease_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 1)


def test_spell_21_disease_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)


def test_spell_21_disease_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 1)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)


def test_spell_21_disease_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 1)


def test_spell_21_disease_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)


def test_spell_21_disease_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_21_disease_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_21_disease_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)


def test_spell_21_disease_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 1)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)


def test_spell_21_disease_J_cures(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_J_cures.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_disease(match_data.current_turn) == 0)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)


def test_spell_21_disease_K_same_turn_cure(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_21_disease_K_same_turn_cure.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # Cure Heavy Wounds cast on the turn the Disease lands cures it (RB battle 92022)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.is_alive == 1)
    assert (p2.affected_by_disease(match_data.current_turn) == 0)

# Poison


def test_spell_22_poison_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 1)


def test_spell_22_poison_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)


def test_spell_22_poison_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 1)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)


def test_spell_22_poison_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 1)


def test_spell_22_poison_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)


def test_spell_22_poison_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_22_poison_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_22_poison_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 0)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)


def test_spell_22_poison_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)
    assert (p1.affected_by_poison(match_data.current_turn) == 1)
    assert (p2.affected_by_poison(match_data.current_turn) == 0)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_22_poison_J_haste_after_cast(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_J_haste_after_cast.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # Poison cast on turn 6, turn 7 is hasted: it extends turn 6, so the countdown starts with turn 8
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.turn_destroyed == 15)
    assert (p2.turn_destroyed == 15)
    # One sickness line per round, on its normal turn (hasted turns 9 and 11 repeat nothing)
    for pid in (1, 2):
        log_sick = [e['turn_num'] for e in match_data.match_log
                    if e['str_code'].startswith('effectSickness') and e['actor_id'] == pid]
        assert (log_sick == [8, 10, 12, 13, 14, 15])


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_22_poison_K_haste_last_round(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_K_haste_last_round.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # The last round is turn 13 plus hasted turn 14: both victims die at the end of turn 14
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.turn_destroyed == 14)
    assert (p2.turn_destroyed == 14)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_22_poison_L_timestop_after_cast(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_L_timestop_after_cast.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # Poison cast on turn 6, turn 7 is time-stopped: it extends turn 6, so the countdown starts with turn 8
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.turn_destroyed == 13)
    assert (p2.turn_destroyed == 13)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_22_poison_M_two_timestops(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_M_two_timestops.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # The last round is turn 13 plus time-stopped turns 14 and 15 (the second from a banked Time Stop):
    # both victims die at the end of the last extra turn
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.turn_destroyed == 15)
    assert (p2.turn_destroyed == 15)


def test_spell_22_poison_N_surrender(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_N_surrender.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # A victim who surrenders on the turn the Poison would kill him surrenders (Bartle: the referees cure him)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.turn_surrendered == 12)


def test_spell_22_poison_O_recast(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_22_poison_O_recast.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    # Poison on turn 6 kills at the end of 12; a second Poison on turn 11 does not postpone it
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.turn_destroyed == 12)


# Cure Light Wounds


def test_spell_23_curelightwounds_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.hp == 0)
    assert (m1.is_alive == 0)


def test_spell_23_curelightwounds_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.hp == 2)


def test_spell_23_curelightwounds_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_23_curelightwounds_J_overheal(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_23_curelightwounds_J_overheal.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.hp == 1)

# Cure Heavy Wounds


def test_spell_24_cureheavywounds_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    assert (m1.hp == -1)


def test_spell_24_cureheavywounds_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    assert (m1.hp == -1)


def test_spell_24_cureheavywounds_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_24_cureheavywounds_J_overheal(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_24_cureheavywounds_J_overheal.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.hp == 1)

# Anti-Spell


def test_spell_25_antispell_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == '-')
    assert (p2gRH == '-')
    # After the Anti-Spell P2 starts from no gestures, so no hand may summon next turn
    assert (match_data.spellbook_class().match_spell_pattern_monsters(match_data, -1) == [])
    assert (match_data.spellbook_class().get_pattern_progress(match_data, 2, -1) == ([], []))


def test_spell_25_antispell_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_25_antispell_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == '-')
    assert (p1gRH == '-')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_25_antispell_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == '-')
    assert (p2gRH == '-')


def test_spell_25_antispell_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_25_antispell_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_25_antispell_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_25_antispell_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == 'S')
    assert (p2gRH == 'W')


def test_spell_25_antispell_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == '-')
    assert (p1gRH == '-')
    assert (p2gLH == 'W')
    assert (p2gRH == 'W')


def test_spell_25_antispell_J_surrender(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_25_antispell_J_surrender.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1gLH = match_data.get_gesture_last(1, 1)
    p1gRH = match_data.get_gesture_last(1, 2)
    p2gLH = match_data.get_gesture_last(2, 1)
    p2gRH = match_data.get_gesture_last(2, 2)
    assert (p1gLH == 'F')
    assert (p1gRH == 'W')
    assert (p2gLH == '-')
    assert (p2gRH == '-')
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.is_alive == 0)


# Blindness


@pytest.mark.parametrize(("def_pov_id", "cast_visible"), [(0, False), (1, True), (2, True)])
def test_spell_26_blindness_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent, cast_visible):
    """While TestFoe is blind, TestFoe's cast lines show to both players but not to an outsider (viewer 0)."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (('TestFoe casts Cause Light Wounds at TestWarlock.' in match_data.log) == cast_visible)


def test_spell_26_blindness_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_26_blindness_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_26_blindness_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_26_blindness_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_26_blindness_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_26_blindness_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_26_blindness_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_26_blindness_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_26_blindness_J_pattern(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_J_pattern.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    assert (p2.affected_by_blindness(match_data.current_turn) == 0)


def test_spell_26_blindness_K_mindspells(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_K_mindspells.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_amnesia(8) == 1)


def test_spell_26_blindness_L_counter(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_L_counter.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.hp == 13)


def test_spell_26_blindness_M_summon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_M_summon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1 is None)


def test_spell_26_blindness_N_wddc_charge(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_N_wddc_charge.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_26_blindness_O_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_O_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Blindness cast at P1 on 10, P1's turn 11 is hasted: P1 sees on 11 (its Missile at P2 hits),
    # is blind on 12-14 (its stab on 14 misses) and sees on 15 (its stab hits)
    assert (p1.effects[11]['Blindness'] == 0)
    assert (p1.effects[12]['Blindness'] == 3)
    assert (p1.effects[14]['Blindness'] == 1)
    assert (p1.effects[15]['Blindness'] == 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)
    log_start = [e for e in match_data.match_log
                 if e['str_code'] == 'effectBlindness1' and e['turn_num'] == 11 and e['actor_id'] == 1]
    assert (len(log_start) == 1)


def test_spell_26_blindness_P_dispel_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_P_dispel_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Blindness cast at P1 on 10 waits for the normal turn 12; P1's Dispel Magic on the hasted turn 11 removes it
    assert (p1.effects[12]['Blindness'] == 0)
    assert ('effectBlindness1' not in [e['str_code'] for e in match_data.match_log])
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_26_blindness_Q_hasted_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_Q_hasted_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Blindness cast at P1 on 10; 11 is hasted and P1's Time Stop makes 12 timestopped:
    # P1 sees on 11 and 12, and is blind on the next three normal turns 13-15
    assert (p1.effects[12]['Blindness'] == 0)
    assert (p1.effects[13]['Blindness'] == 3)
    assert (p1.effects[15]['Blindness'] == 1)
    assert (p1.effects[16]['Blindness'] == 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_26_blindness_R_remove_ench_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_26_blindness_R_remove_ench_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Blindness cast at P1 on 10 waits for the normal turn 12; P1's Remove Enchantment on the hasted turn 11 removes it
    assert (p1.effects[12]['Blindness'] == 0)
    assert ('effectBlindness1' not in [e['str_code'] for e in match_data.match_log])
    assert (p1.hp == 15)
    assert (p2.hp == 15)


# Invisibility


def test_spell_27_invisibility_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    # An outsider (viewer 0) does not see the gestures of an invisible participant
    assert (match_data.get_gesture_filtered(1, 10, 1, pov_id=0) == '?')
    # P1's hands show S, then a hidden gesture: it can be F, so both may summon a goblin (SFW) next turn.
    # P2's gestures are seen and lead to no summon.
    spellbook = match_data.spellbook_class()
    assert (sorted(set(spellbook.match_spell_pattern_monsters(match_data, 0))) == [11, 12])
    assert (sorted(set(spellbook.match_spell_pattern_monsters(match_data, 2))) == [11, 12])
    # P1 knows their own gestures
    assert (spellbook.match_spell_pattern_monsters(match_data, 1) == [])
    assert (spellbook.get_pattern_progress(match_data, 1, 1) == ([], []))
    # P2 showed WFP/SFW: WFPSFW is under way on the left hand, one W of it on the right hand
    progress_lh, progress_rh = spellbook.get_pattern_progress(match_data, 2, 0)
    assert ([p['gestures_made'] for p in progress_lh if p['notation'] == 'WFPSFW'] == [3])
    assert ([p['gestures_made'] for p in progress_rh if p['notation'] == 'WFPSFW'] == [1])


def test_spell_27_invisibility_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 15)


def test_spell_27_invisibility_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_27_invisibility_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 15)


def test_spell_27_invisibility_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 15)


def test_spell_27_invisibility_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_27_invisibility_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 12)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_27_invisibility_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_27_invisibility_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_27_invisibility_J_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_J_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Invisibility cast at P1 on 10, P1's turn 11 is hasted: P1 is invisible on 12-14
    # (P2's Missile on 14 misses) and visible on 15 (P2's Missile on 16 hits)
    assert (p1.effects[11]['Invisibility'] == 0)
    assert (p1.effects[12]['Invisibility'] == 3)
    assert (p1.effects[14]['Invisibility'] == 1)
    assert (p1.effects[15]['Invisibility'] == 0)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_27_invisibility_K_dispel_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_K_dispel_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Invisibility cast at P1 on 10 waits for the normal turn 12; P1's Dispel Magic on the hasted turn 11 removes it
    assert (p1.effects[12]['Invisibility'] == 0)
    assert ('effectInvisibility1' not in [e['str_code'] for e in match_data.match_log])
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_27_invisibility_L_remove_ench_hasted_turn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_27_invisibility_L_remove_ench_hasted_turn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # Invisibility cast at P1 on 10 waits for the normal turn 12; P1's Remove Enchantment on the hasted turn 11 removes it
    assert (p1.effects[12]['Invisibility'] == 0)
    assert ('effectInvisibility1' not in [e['str_code'] for e in match_data.match_log])
    assert (p1.hp == 15)
    assert (p2.hp == 15)

# Permanency


def test_spell_28_permanency_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield_permanent(match_data.current_turn) == 1)


def test_spell_28_permanency_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_pshield_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_pshield(match_data.current_turn) == 0)


def test_spell_28_permanency_J_dualhand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_J_dualhand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_haste_permanent(match_data.current_turn) == 1)


def test_spell_28_permanency_K_amnesia(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_K_amnesia.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.affected_by_amnesia_permanent(match_data.current_turn) == 1)
    # Permanent Amnesia: TestFoe may commit suicide
    assert (match_data.may_commit_suicide(p2.id) is True)
    assert (match_data.get_gesture_filtered(p2.id, 8, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 8, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 10, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 10, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 11, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 11, 2) == 'W')
    # Turn 12: both of TestFoe's hands repeat their last gestures; TestWarlock's hands are free
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_gesture_options(match_data, p2.id) == (['W'], ['W']))
    assert (spellbook.get_gesture_options(match_data, p1.id) == (spellbook.valid_gestures, spellbook.valid_gestures))


def test_spell_28_permanency_L_fear(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_L_fear.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.affected_by_fear_permanent(match_data.current_turn) == 1)
    assert (match_data.get_gesture_filtered(p2.id, 8, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 8, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 10, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 10, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 11, 1) == '>')
    assert (match_data.get_gesture_filtered(p2.id, 11, 2) == 'P')
    # Turn 12: both of TestFoe's hands offer only the gestures a participant under Fear can make
    spellbook = match_data.spellbook_class()
    feared = spellbook.valid_gestures_feared
    assert (spellbook.get_gesture_options(match_data, p2.id) == (feared, feared))


def test_spell_28_permanency_M_confusion(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_M_confusion.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.affected_by_confusion_permanent(match_data.current_turn) == 1)
    assert (match_data.get_gesture_filtered(p2.id, 8, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 8, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 1) == 'S')
    assert (match_data.get_gesture_filtered(p2.id, 9, 2) == 'C')
    assert (match_data.get_gesture_filtered(p2.id, 10, 1) == 'S')
    assert (match_data.get_gesture_filtered(p2.id, 10, 2) == 'C')
    assert (match_data.get_gesture_filtered(p2.id, 11, 1) == 'S')
    assert (match_data.get_gesture_filtered(p2.id, 11, 2) == 'C')
    # Turn 12: the permanent Confusion repeats S on TestFoe's left hand; the right hand is free
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_gesture_options(match_data, p2.id) == (['S'], spellbook.valid_gestures))


def test_spell_28_permanency_N_charm_person(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_N_charmperson.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.affected_by_charm_person_permanent(match_data.current_turn) == 1)
    # Permanent Charm Person: TestFoe may commit suicide
    assert (match_data.may_commit_suicide(p2.id) is True)
    # The permanent charm repeats TestFoe's left hand; TestFoe charms nobody
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_charm_person_victims(match_data, 1) == {2: 21})
    assert (spellbook.get_charm_person_victims(match_data, 2) == {})
    # So TestFoe's left hand repeats its last gesture '-'; the right hand is free
    assert (spellbook.get_gesture_options(match_data, p2.id) == (['-'], spellbook.valid_gestures))
    assert (match_data.get_gesture_filtered(p2.id, 8, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 8, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 1) == '-')
    assert (match_data.get_gesture_filtered(p2.id, 9, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 10, 1) == '-')
    assert (match_data.get_gesture_filtered(p2.id, 10, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 11, 1) == '-')
    assert (match_data.get_gesture_filtered(p2.id, 11, 2) == 'W')


def test_spell_28_permanency_O_paralysis(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_O_paralysis.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.affected_by_paralysis_permanent(match_data.current_turn) == 1)
    # Permanent Paralysis: TestFoe may commit suicide
    assert (match_data.may_commit_suicide(p2.id) is True)
    assert (match_data.get_gesture_filtered(p2.id, 8, 1) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 8, 2) == 'W')
    assert (match_data.get_gesture_filtered(p2.id, 9, 1) == 'P')
    assert (match_data.get_gesture_filtered(p2.id, 9, 2) == 'S')
    assert (match_data.get_gesture_filtered(p2.id, 10, 1) == 'P')
    assert (match_data.get_gesture_filtered(p2.id, 10, 2) == 'F')
    assert (match_data.get_gesture_filtered(p2.id, 11, 1) == 'P')
    assert (match_data.get_gesture_filtered(p2.id, 11, 2) == 'D')


def test_spell_28_permanency_P_invis_blind(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_P_invis_blind.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    spaced_gesture_history = 1
    participant_id = 1
    pov_id = 2
    hand_id = 1
    lh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    hand_id = 2
    rh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    assert (lh_gestures[9] == '?')
    assert (rh_gestures[9] == '?')
    assert (lh_gestures[12] == '?')
    assert (rh_gestures[12] == '?')
    participant_id = 2
    pov_id = 1
    hand_id = 1
    lh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    hand_id = 2
    rh_gestures = 'B' + match_data.get_gesture_history(participant_id, hand_id, spaced_gesture_history, pov_id)
    assert (lh_gestures[9] == '?')
    assert (rh_gestures[9] == '?')
    assert (lh_gestures[12] == '?')
    assert (rh_gestures[12] == '?')


def test_spell_28_permanency_R_confusemonster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_R_confusemonster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.states[8]['attack_id'] == m1.states[9]['attack_id'] == m1.states[10]['attack_id'])


def test_spell_28_permanency_S_charmperson_antispell(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """Permanent Charm Person repeats the first charmed gesture; an Anti-Spell does not turn it into '-'."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_S_charmperson_antispell.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p2.affected_by_charm_person_permanent(match_data.current_turn) == 1)
    assert (p2.states[11]['antispelled'])
    assert (match_data.get_gesture(p2.id, 9, 1) == 'D')
    assert (match_data.get_gesture(p2.id, 12, 1) == 'D')
    assert (match_data.get_gesture(p2.id, 13, 1) == 'D')


def test_spell_28_permanency_T_unpermanentable(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """An order for a hand casting a spell that can't be made permanent (Poison) uses Permanency up and logs the
    attempt; the spell keeps its normal duration."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_T_unpermanentable.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.affected_by_permanency(match_data.current_turn) == 0)
    log_attempt = [e for e in match_data.match_log
                   if e['str_code'] == 'effectPermanency' and e['turn_num'] == 8]
    assert (len(log_attempt) == 1)
    # Poison's 6 turns plus the cast turn, not a permanent duration
    assert (p2.effects[8]['Poison'] == 7)


def test_spell_28_permanency_U_nospell(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """An order for a hand that casts no spell is ignored: Permanency stays and makes the next turn's Protection
    permanent."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_U_nospell.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    assert (p1.affected_by_pshield_permanent(match_data.current_turn) == 1)


def test_spell_28_permanency_V_charmperson_firstturn(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """On a permanent Charm Person's first turn the charmer picks the hand and gesture (get_charm_person_victims)."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_28_permanency_V_charmperson_firstturn.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    spellbook = match_data.spellbook_class()
    # TestWarlock's Charm Person on TestFoe, made permanent on turn 8, acts from turn 9
    assert (match_data.current_turn == 9)
    assert (p2.affected_by_charm_person_permanent(match_data.current_turn) == 1)
    assert (spellbook.get_charm_person_victims(match_data, 1) == {2: 0})


# Delay Effect


def test_spell_29_delayeffect_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_29_delayeffect_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_29_delayeffect_J_multisummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_J_multisummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 13)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    assert (m1.is_alive == 1)
    assert (m2.is_alive == 0)


def test_spell_29_delayeffect_K_dualhand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_K_dualhand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_29_delayeffect_L_nospell(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """An order for a hand that casts no spell is ignored: Delay Effect stays and banks the next turn's Shield."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_L_nospell.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    assert (p1.get_delayed_spell(match_data.current_turn) is not None)
    assert ('Stored: Shield' in match_data.get_status_string_actor_by_id(1))
    assert (match_data.get_status_actor_by_id(1) == {
        'id': 1, 'name': 'TestWarlock', 'hp': 15, 'is_alive': True, 'has_surrendered': False, 'effects': {},
        'delayed_spell_id': 31, 'controller_id': None, 'attack_id': None})
    # On turn 7 P1 still had Delay Effect, and no banked spell
    status = match_data.get_status_actor_by_id(1, 7)
    assert (status['effects'] == {'DelayEffect': 3})
    assert (status['delayed_spell_id'] is None)
    # The banked Shield summons nothing: no banked summon ID is offered as a target
    spellbook = match_data.spellbook_class()
    assert (spellbook.get_ids_banked_summon_targets(match_data) == [])


def test_spell_29_delayeffect_M_banked_order(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """The monster of a fired banked summon appears at its summoner's banked summon ID (x 10 + 4), and its controller
    directs it with an attack order for that ID."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_M_banked_order.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    # Summon Goblin banked on turn 7 and fired on turn 10: created on turn 10, at TestWarlock's banked summon ID
    assert (m1.turn_created == 10)
    assert (m1.summoner_hand_id == 14)
    # Ordered to attack nobody
    assert (m1.attack_id == 0)
    assert (p2.hp == 15)
    # Turn 11 opens with nothing banked: no banked summon ID is offered as a target
    p1 = match_data.get_participant_by_id(1, 0)
    spellbook = match_data.spellbook_class()
    assert (match_data.current_turn == 11)
    assert (p1.get_delayed_spell(match_data.current_turn) is None)
    assert (spellbook.get_ids_banked_summon_targets(match_data) == [])


def test_spell_29_delayeffect_N_banked_target(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A spell at a banked summon ID reaches the monster the banked summon makes that turn."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_N_banked_target.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    # TestFoe's Magic Missile at TestWarlock's banked summon ID (14) on turn 10: the cast line names the summoner
    log_cast = [e for e in match_data.match_log
                if e['str_code'] == 'castGenericBankedSummon' and e['turn_num'] == 10 and e['actor_id'] == 2]
    assert (len(log_cast) == 1)
    assert (log_cast[0]['target_id'] == 1)
    # The missile kills the fired goblin, not TestWarlock
    assert (m1.is_alive == 0)
    assert (p1.hp == 15)


def test_spell_29_delayeffect_O_banked_samehand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A hand reaches only the monster it summons this turn, not the monster of a banked summon it cast earlier.

    TestWarlock's RH banks Summon Goblin on turn 7 and casts it again on turn 10, the turn she fires the banked one.
    """
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_O_banked_samehand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    m2 = match_data.get_monster_by_id(102, 0)
    # The fired goblin is created first, at the banked summon ID; the new one at the RH
    assert (m1.summoner_hand_id == 14)
    assert (m2.summoner_hand_id == 12)
    # TestFoe's Magic Missile at TestWarlock's RH kills the new goblin only
    assert (m1.is_alive == 1)
    assert (m2.is_alive == 0)
    # The turn-10 RH order (attack nobody) reaches the new goblin only, and the bank-turn RH order (attack TestWarlock)
    # is dropped: the fired goblin attacks its default target, TestFoe
    assert (m2.attack_id == 0)
    assert (m1.attack_id == 2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_29_delayeffect_P_banked_firedbefore(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A banked summon ID reaches only a monster made this turn: the goblin fired on turn 9 is out of its reach on turn 10."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_P_banked_firedbefore.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    # TestFoe's Magic Missile at TestWarlock's banked summon ID on turn 10 hits nobody
    assert (m1.is_alive == 1)
    assert (p1.hp == 15)
    # The goblin attacks TestFoe on turns 9 and 10
    assert (p2.hp == 13)


def test_spell_29_delayeffect_Q_banked_blindness(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """Blindness at a banked summon ID destroys the fired monster before it attacks."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_Q_banked_blindness.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    assert (p2.hp == 15)


def test_spell_29_delayeffect_R_banked_removeench(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """Remove Enchantment at a banked summon ID destroys the fired monster at the end of the turn, after it attacks."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_R_banked_removeench.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    assert (p2.hp == 14)


def test_spell_29_delayeffect_S_bankedathand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A spell banked at a hand stays aimed at the monster that hand summoned on the turn the spell was banked."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_S_bankedathand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    # TestWarlock's Magic Missile, banked on turn 7 at TestFoe's RH (22) as it summons the goblin, fired on turn 9:
    # the cast line names the goblin
    log_cast = [e for e in match_data.match_log
                if e['str_code'] == 'castDelayedPoM' and e['turn_num'] == 9 and e['actor_id'] == 1]
    assert (len(log_cast) == 1)
    assert (log_cast[0]['target_id'] == 101)
    # The missile kills the goblin: it attacks TestWarlock on turns 7-9, not on turn 10
    assert (m1.is_alive == 0)
    assert (p1.hp == 12)


def test_spell_29_delayeffect_T_bankedathand_nosummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A spell banked at a hand that summons nothing that turn goes to nobody, even if the hand summons a monster on
    the turn the spell is fired."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_T_bankedathand_nosummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    # TestWarlock's Magic Missile, banked on turn 7 at TestFoe's RH, fired on turn 9 as that hand summons a goblin
    log_cast = [e for e in match_data.match_log
                if e['str_code'] == 'castDelayedNobody' and e['turn_num'] == 9 and e['actor_id'] == 1]
    assert (len(log_cast) == 1)
    # The goblin lives and attacks TestWarlock on turns 9 and 10
    assert (m1.is_alive == 1)
    assert (p1.hp == 13)


def test_spell_29_delayeffect_U_bankedatbankedsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A spell banked at a banked summon ID stays aimed at the monster that banked summon made on the turn the spell
    was banked."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_U_bankedatbankedsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    # TestFoe's Magic Missile, banked on turn 10 at TestWarlock's banked summon ID (14) as her banked goblin appears,
    # fired on turn 12: the cast line names the goblin
    log_cast = [e for e in match_data.match_log
                if e['str_code'] == 'castDelayedPoM' and e['turn_num'] == 12 and e['actor_id'] == 2]
    assert (len(log_cast) == 1)
    assert (log_cast[0]['target_id'] == 101)
    # The missile kills the goblin: it attacks TestFoe on turns 10-12, not on turn 13
    assert (m1.is_alive == 0)
    assert (p2.hp == 12)


def test_spell_29_delayeffect_V_banked_raisedead_dead(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """A banked Raise Dead at a dead target reaches it when fired, as a Raise Dead cast directly does."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_V_banked_raisedead_dead.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101, 0)
    # TestFoe's goblin, killed by TestFoe's Magic Missile on turn 5; TestWarlock's Raise Dead at it, banked on turn 7,
    # fired on turn 8: the goblin rises and joins TestWarlock
    log_risen = [e for e in match_data.match_log
                 if e['str_code'] == 'castRaiseDeadActorRisen' and e['turn_num'] == 8 and e['actor_id'] == 1]
    assert (len(log_risen) == 1)
    assert (log_risen[0]['target_id'] == 101)
    assert (m1.is_alive == 1)
    assert (m1.hp == 1)
    assert (m1.controller_id == 1)


def test_spell_29_delayeffect_W_bankedsummon_offered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):
    """While a participant holds a banked summon, their banked summon ID is offered as a target
    (get_ids_banked_summon_targets)."""
    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_29_delayeffect_W_bankedsummon_held.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    spellbook = match_data.spellbook_class()
    # TestWarlock's Summon Goblin, banked on turn 7, is still held as turn 10 opens
    assert (match_data.current_turn == 10)
    assert (spellbook.get_ids_banked_summon_targets(match_data) == [14])

# Remove Enchantment


def test_spell_30_removeenchantment_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_30_removeenchantment_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_30_removeenchantment_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_30_removeenchantment_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 0)


def test_spell_30_removeenchantment_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_30_removeenchantment_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_30_removeenchantment_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_30_removeenchantment_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 1)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)


def test_spell_30_removeenchantment_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_30_removeenchantment_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_resist_heat_permanent(match_data.current_turn) == 0)
    assert (p2.affected_by_resist_heat_permanent(match_data.current_turn) == 1)

# Shield


def test_spell_31_shield_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_31_shield_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_31_shield_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_31_shield_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_31_shield_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_31_shield_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == 1)
    assert (m1.is_alive == 1)


def test_spell_31_shield_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == 1)
    assert (m1.is_alive == 1)
    # The shielded turn keeps its value once it ends; only the next turn gets the ticked-down one
    assert (m1.effects[10]['PShield'] == 1)
    assert (m1.effects[11]['PShield'] == 0)


def test_spell_31_shield_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_31_shield_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_31_shield_J_monster_timestopped(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_J_monster_timestopped.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.turn_destroyed == 6)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_spell_31_shield_K_monster_before_timestop(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_31_shield_K_monster_before_timestop.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.turn_destroyed == 5)

# Magic Missile


def test_spell_32_magicmissile_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_32_magicmissile_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_32_magicmissile_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_32_magicmissile_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_spell_32_magicmissile_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_32_magicmissile_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == 0)
    assert (m1.is_alive == 0)


def test_spell_32_magicmissile_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == 0)
    assert (m1.is_alive == 0)


def test_spell_32_magicmissile_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 15)


def test_spell_32_magicmissile_J_shielded(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_32_magicmissile_J_shielded.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)

# Cause Light Wounds


def test_spell_33_causelightwounds_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_33_causelightwounds_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_33_causelightwounds_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 13)
    assert (p2.hp == 15)


def test_spell_33_causelightwounds_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 13)


def test_spell_33_causelightwounds_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_33_causelightwounds_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -1)
    assert (m1.is_alive == 0)


def test_spell_33_causelightwounds_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -1)
    assert (m1.is_alive == 0)


def test_spell_33_causelightwounds_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_33_causelightwounds_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_33_causelightwounds_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 13)
    assert (p2.hp == 15)

# Cause Heavy Wounds


def test_spell_34_causeheavywounds_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 12)


def test_spell_34_causeheavywounds_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_34_causeheavywounds_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 12)
    assert (p2.hp == 15)


def test_spell_34_causeheavywounds_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 12)


def test_spell_34_causeheavywounds_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_34_causeheavywounds_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -2)
    assert (m1.is_alive == 0)


def test_spell_34_causeheavywounds_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -2)
    assert (m1.is_alive == 0)


def test_spell_34_causeheavywounds_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_34_causeheavywounds_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_34_causeheavywounds_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 12)
    assert (p2.hp == 15)

# Fireball


def test_spell_35_fireball_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)


def test_spell_35_fireball_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_35_fireball_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 15)


def test_spell_35_fireball_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)


def test_spell_35_fireball_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_35_fireball_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -4)
    assert (m1.is_alive == 0)


def test_spell_35_fireball_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -4)
    assert (m1.is_alive == 0)


def test_spell_35_fireball_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_35_fireball_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 15)


def test_spell_35_fireball_J_resistheat(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_35_fireball_J_resistheat.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)

# Lightning Bolt


def test_spell_36_lightningbolt_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)


def test_spell_36_lightningbolt_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_36_lightningbolt_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 15)


def test_spell_36_lightningbolt_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)


def test_spell_36_lightningbolt_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_36_lightningbolt_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -4)
    assert (m1.is_alive == 0)


def test_spell_36_lightningbolt_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (m1.hp == -4)
    assert (m1.is_alive == 0)


def test_spell_36_lightningbolt_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_spell_36_lightningbolt_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_lightningbolt_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 15)


def test_spell_36_clapoflightning_J_double(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_clapoflightning_J_double.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 10)


def test_spell_36_clapoflightning_K_mirror_double(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_36_clapoflightning_K_mirror_double.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 5)


# Finger of Death


def test_spell_38_fingerofdeath_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)


def test_spell_38_fingerofdeath_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_38_fingerofdeath_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)


def test_spell_38_fingerofdeath_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)


def test_spell_38_fingerofdeath_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)


def test_spell_38_fingerofdeath_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (m1.is_alive == 0)


def test_spell_38_fingerofdeath_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 1)
    assert (m1.is_alive == 0)


def test_spell_38_fingerofdeath_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)


def test_spell_38_fingerofdeath_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_38_fingerofdeath_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)

# Fire Storm


def test_spell_39_firestorm_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_J_resistheat(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_J_resistheat.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_39_firestorm_K_fireelem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_K_fireelem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    m3 = match_data.get_monster_by_id(103, 0)
    # the fire elemental must exist (be summoned) and be absorbed by the storm
    assert (m3 is not None and m3.monster_type == 5)
    assert (m3.is_alive == 0)


def test_spell_39_firestorm_L_iceelem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_L_iceelem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 1)


def test_spell_39_firestorm_M_icestorm(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_39_firestorm_M_icestorm.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 1)

# Ice Storm


def test_spell_40_icestorm_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_J_resistcold(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_J_resistcold.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_K_iceelem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_K_iceelem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 10)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_spell_40_icestorm_L_fireelem(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_L_fireelem.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 1)


def test_spell_40_icestorm_M_fireball(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_spell_40_icestorm_M_fireball.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 10)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 1)


# Stab


def test_action_01_stab_A_deftarget(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_A_deftarget.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_action_01_stab_B_nobody(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_B_nobody.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_action_01_stab_C_self(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_C_self.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_action_01_stab_D_oppo(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_D_oppo.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_action_01_stab_E_hand(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_E_hand.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_action_01_stab_F_newsummon(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_F_newsummon.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    assert (m1.hp == 0)


def test_action_01_stab_G_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_G_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)
    assert (m1.hp == 0)


def test_action_01_stab_H_countered(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_H_countered.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_action_01_stab_I_mirrored(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_I_mirrored.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 14)


def test_action_01_stab_J_shielded(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_01_stab_J_shielded.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.hp == 15)
    assert (p2.hp == 15)

# Surrender


def test_action_02_surrender(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_02_surrender.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 1)
    assert (p1.hp == 15)
    assert (p2.hp == 15)


def test_action_02_surrender_B_opponent_dies(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_02_surrender_B_opponent_dies.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    # P1's P/P completes two Cause Light Wounds that kill P2: the surrender is void and P1 wins (RB rule)
    log_codes = [e['str_code'] for e in match_data.match_log]
    assert (p1.is_alive == 1)
    assert (p1.turn_surrendered == -1)
    assert (p2.is_alive == 0)
    assert ('resultActorSurrenders' not in log_codes)
    assert ('resultActorVictorious' in log_codes)
    assert ('resultDraw' not in log_codes)
    # P2 is dead, but not by surrender
    status = match_data.get_status_actor_by_id(2)
    assert (status['is_alive'] is False)
    assert (status['has_surrendered'] is False)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_action_02_surrender_C_two_teams(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_02_surrender_C_two_teams.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    p3 = match_data.get_participant_by_id(3, 0)
    # P1 and P2 (two teams) surrender while P3 dies: the surrenders stand and the match is a draw
    log_codes = [e['str_code'] for e in match_data.match_log]
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 0)
    assert (p3.is_alive == 0)
    assert (p1.turn_surrendered == 14)
    assert (p2.turn_surrendered == 14)
    assert (match_data.get_status_actor_by_id(1)['has_surrendered'] is True)
    assert (log_codes.count('resultActorSurrenders') == 2)
    assert ('resultDraw' in log_codes)
    assert ('resultActorVictorious' not in log_codes)

# Suicide


def test_action_03_suicide(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_03_suicide.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 1)
    assert (p2.is_alive == 0)
    assert ('resultActorSuicides' in [e['str_code'] for e in match_data.match_log])


def test_action_03_suicide_B_permanent_fear(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_03_suicide_B_permanent_fear.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2, 0)
    # Permanent Fear does not prevent surrender, so P2's forfeit order is refused
    assert (p2.is_alive == 1)
    assert ('resultActorSuicides' not in [e['str_code'] for e in match_data.match_log])


# Draw and Double Death

def test_action_04_draw(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_04_draw.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 0)
    assert (match_data.match_status == match_data.MATCH_STATUS_FINISHED)


def test_action_05_all_dead(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_action_05_all_dead.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, 0)
    p2 = match_data.get_participant_by_id(2, 0)
    assert (p1.is_alive == 0)
    assert (p2.is_alive == 0)
    assert (match_data.match_status == match_data.MATCH_STATUS_FINISHED)


# Special cases

def test_special_spell_selection(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_spell_selection.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.monster_type == 2)


def test_special_order_hand_priority(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_order_hand_priority.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.affected_by_blindness(6) == 1)
    assert (p2.affected_by_blindness(6) == 0)


def test_special_mirror_para_monster(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_mirror_para_monster.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    m1 = match_data.get_monster_by_id(101)
    assert (m1.monster_type == 1)
    assert (match_data.get_gesture_filtered(p2.id, 6, 1) == 'F')
    # No paralyze order: the right hand is paralyzed, and stored so that the same caster's Paralysis keeps it
    assert (p1.states[7]['paralyzed_hand_id'] == p1.rh_id)


def test_special_double_delay(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_double_delay.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (match_data.get_gesture_filtered(p2.id, 10, 1) == '-')
    assert (match_data.get_gesture_filtered(p2.id, 10, 2) == '-')
    assert (p1.states[match_data.current_turn]['delayed_spell'] is not None)


def test_special_delay_corruption(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_delay_corruption.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 13)
    assert (p2.hp == 15)
    assert (match_data.get_gesture_filtered(p2.id, 11, 1) == '-')
    assert (match_data.get_gesture_filtered(p2.id, 11, 2) == '-')


def test_special_delay_dispel_and_monsters(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_delay_dispel_and_monsters.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 14)
    assert (p2.hp == 13)
    m1 = match_data.get_monster_by_id(101, 0)
    assert (m1.is_alive == 0)


def test_special_bh_cast_double_firestorm(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_bh_cast_double_firestorm.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 10)
    assert (p2.hp == 10)


def test_special_bh_cast_blindness_missile(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_bh_cast_blindness_missile.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    assert (p1.hp == 15)
    assert (p2.hp == 15)
    assert (p2.affected_by_blindness(7) == 1)


def test_special_mindclash_strips_permaspell(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_mindclash_strips_permaspell.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    assert (p2.affected_by_paralysis_permanent(12) is True)


def test_special_countered_mindspells_log_clash(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_countered_mindspells_log_clash.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    log_clash = [e for e in match_data.match_log
            if e['str_code'] == 'effectMindSpellCancel' and e['turn_num'] == 6]
    assert (len(log_clash) == 0)


def test_special_mindclash_permanent_m(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_mindclash_permanent_m.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    m1 = match_data.get_monster_by_id(101, 0)
    assert m1.affected_by_paralysis_permanent(8) is False


def test_special_mindclash_permanent_p(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_mindclash_permanent_p.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p2 = match_data.get_participant_by_id(2)
    assert p2.affected_by_paralysis_permanent(9) is False

def test_special_summongoblin_horde(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_summongoblin_horde.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    monster_names = []
    for m_id in match_data.get_ids_monsters():
        monster_names.append(match_data.get_name_by_id(m_id))
    assert (len(monster_names) == 16)
    assert (len(set(monster_names)) == 16)


@pytest.mark.parametrize("match_players_init", [PLAYERS_3])
def test_special_melee_summon_at_orphan(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_melee_summon_at_orphan.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1, False)
    p2 = match_data.get_participant_by_id(2)
    p3 = match_data.get_participant_by_id(3)
    m1 = match_data.get_monster_by_id(101)
    m2 = match_data.get_monster_by_id(102)
    assert (p1.hp == 15)
    assert (p1.is_alive is False)
    assert (p2.hp == 10)
    assert (p3.hp == 15)
    assert (m1.is_alive is True)
    assert (m2.is_alive is True)
    assert (m1.controller_id == 1)
    assert (m2.controller_id == 1)
    assert (m2.attack_id == 0)


@pytest.mark.parametrize("match_players_init", [PLAYERS_4] * 11)
def test_special_seeded_random_targets(available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id, stay_silent):

    match_json_filename = os.path.join('tests_spellbinder', 'test_special_seeded_random_targets.json')
    match_data = run_test(match_json_filename, stay_silent, available_spellbooks, match_spellbook, match_id, match_players_init, lang_code, def_pov_id)
    p1 = match_data.get_participant_by_id(1)
    p2 = match_data.get_participant_by_id(2)
    p3 = match_data.get_participant_by_id(3)
    p4 = match_data.get_participant_by_id(4)
    assert (p1.hp == 15)
    assert (p2.hp == 14)
    assert (p3.hp == 15)
    assert (p4.hp == 14)
