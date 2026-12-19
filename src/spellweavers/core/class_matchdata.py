import random
from typing import TYPE_CHECKING, Final, Generic, TypeVar

if TYPE_CHECKING:
    from spellweavers.core.class_orders import Orders

from spellweavers.core.class_actor import Actor, Monster, Participant
from spellweavers.tools_engine import import_name

P = TypeVar('P', bound=Participant)
M = TypeVar('M', bound=Monster)


class MatchData(Generic[P, M]):
    """Base class for various match data.

    Contains:
        match ID: match ID
        match_status: match status {0: created, -1: cancelled, 1: started=ongoing, 2: finished}
        current_turn: current turn number
        participant_list: lists of participants
        monster_list: list of monsters
        match_gestures: log of match gestures for all players
        match_log: log of match events for output
        text_strings: localized text strings for output
        spell_names, effect_names, monster_names, monster_classes: additional localized text for output
    """

    DATA_HAND_ID_OFFSET: Final[int] = 10
    DATA_MONSTER_ID_OFFSET: Final[int] = 100

    MATCH_STATUS_CANCELLED: Final[int] = -1
    MATCH_STATUS_CREATED: Final[int] = 0
    MATCH_STATUS_ONGOING: Final[int] = 1
    MATCH_STATUS_FINISHED: Final[int] = 2
    PRONOUN_MULTIPLIER: Final[int] = 10
    PRONOUN_FORM_SUB: Final[int] = 1
    PRONOUN_FORM_OBJ: Final[int] = 2
    PRONOUN_FORM_DP: Final[int] = 3
    PRONOUN_FORM_IP: Final[int] = 4

    LOG_GESTURE: Final[int] = 1
    LOG_SPELLCAST: Final[int] = 2
    LOG_SUMMON_BASIC: Final[int] = 3
    LOG_SUMMON_ELEM: Final[int] = 4
    LOG_TARGET_NOBODY: Final[int] = 5
    LOG_ATTACK_AND_SPECIALS: Final[int] = 6
    LOG_SHIELDS: Final[int] = 7
    LOG_MINDSPELLS: Final[int] = 8
    LOG_DAMAGE_AND_POISON: Final[int] = 9
    LOG_COUNTERS_AND_DEFLECTS: Final[int] = 10
    LOG_ACTOR_DEATH: Final[int] = 11
    LOG_VICTORY_AND_DRAW: Final[int] = 12

    # Monsters attack only the living: an attack order at a dead target sends the monster at nobody (both rulesets)
    ATTACK_TARGET_ALIVE_ONLY = True

    pronoun_codes = {
        1: 'pronounThey',
        2: 'pronounThem',
        3: 'pronounTheir',
        4: 'pronounTheirs',
        11: 'pronounShe',
        12: 'pronounHer',
        13: 'pronounHer',
        14: 'pronounHers',
        21: 'pronounHe',
        22: 'pronounHim',
        23: 'pronounHis',
        24: 'pronounHis',
    }

    def __init__(self, match_id: int, match_seed: int | None = None) -> None:
        """Init MatchData.

        Arguments:
            match_id (int): match ID
            match_seed (int | None, optional): secret per-match seed for random decisions, see get_rng().
                None keeps the old formula, which anyone who knows match_id can recompute.
        """
        self.match_id: int = match_id
        self.match_seed: int | None = match_seed
        self.match_status: int = self.MATCH_STATUS_CREATED
        self.current_turn: int = 0

        self.participant_list: list[P] = []
        self.monster_list: list[M] = []
        self.match_log: list[dict] = []

        self.monster_classes: dict[int, str] = {}

        self.monster_name_codes: dict[int, list[int]] = {}
        self.monster_names: dict[int, list[str]] = {}

        self.match_gestures: dict[int, dict[int, dict[str, str]]] = {}
        self.text_strings: dict[str, str] = {}
        self.spell_names: dict[int, str] = {}
        self.effect_names: dict[str, str] = {}

        self.log: list[str] = []

    def init_actors_tmp(self, participants: list) -> None:
        """Populate self.participant_list with match participants.

        Arguments:
            participants (list): participants initial data
        """
        for p in participants:
            # Create new Participant instance
            new_participant = self.create_participant(p['player_id'], p['gender'], p['player_name'], p['team_id'])
            # Set participant ID and hand IDs
            new_participant.set_actor_id(self.get_next_participant_id())
            new_participant.set_hands_ids(self.DATA_HAND_ID_OFFSET)
            # Add participant to the match
            self.participant_list.append(new_participant)

    def add_gestures(self, participant_id: int, turn_num: int, gesture_lh: str, gesture_rh: str) -> None:
        """Add gestures to the match history, i.e. to self.match_gestures.

        These gestures were taken from player_orders,
        validated in match_orders.validate_orders(),
        and possibly changed by spell effects in match_spellbook.determine_gestures().

        Arguments:
            participant_id (int): ID of the participant who made gestures
            turn_num (int): number of turn on which the gestures were made
            gesture_lh (string): left hand gesture from SpellBook.valid_gestures set
            gesture_rh (string): right hand gesture from SpellBook.valid_gestures set
        """
        g = {
            'gLH': gesture_lh,
            'gRH': gesture_rh,
        }

        if participant_id not in self.match_gestures:
            self.match_gestures.update({participant_id: {}})
        self.match_gestures[participant_id].update({turn_num: g})

    # GET functions

    def get_match_status_ongoing(self) -> bool:
        """Return True if the match is ongoing, False otherwise.

        Returns:
            bool: match ongoing flag
        """
        return self.match_status == self.MATCH_STATUS_ONGOING

    def get_match_status_finished(self) -> bool:
        """Return True if the match is finished, False otherwise.

        Returns:
            bool: match finished flag
        """
        return self.match_status == self.MATCH_STATUS_FINISHED

    def get_effect_name(self, code: str) -> str:
        """Return effect name.

        Arguments:
            code (string): effect code for loc file

        Returns:
            string: effect text string
        """
        return self.effect_names.get(code, '')

    def get_pronoun_code(self, gender_id: int, form_id: int) -> str:
        """Return a pronoun code corresponding to ID.

        Third-person, singular number pronouns are chosen as per https://en.wikipedia.org/wiki/Pronoun
        and https://en.wikipedia.org/wiki/English_personal_pronouns
        Genders are Epicene, Feminine, Masculine
        Forms are Subject, Object, Dependent possessive, Independent possessive

        Arguments:
            gender_id (int): gender ID
            form_id (int): form ID

        Returns:
            string: pronoun code
        """
        code_id = gender_id * self.PRONOUN_MULTIPLIER + form_id

        return self.pronoun_codes.get(code_id, '')

    def get_text_strings_by_code(self, code: str) -> str:
        """Return a string template for later formatting and output.

        Arguments:
            code (string): text code name of a localized unformatted string

        Returns:
            string: localized unformatted string if the code is found, empty string otherwise
        """
        # Debug
        # if code not in self.text_strings:
        #     raise NameError('Missing Loc String ' + code + '!')
        return self.text_strings.get(code, '')

    def get_gesture(self, participant_id: int, turn_num: int, hand: int) -> str:
        """Return the gesture for this participant and this turn and hand.

        Arguments:
            participant_id (int): ID of the participant who made the gesture
            turn_num (int): the number of the turn
            hand (int): {1: left hand, 2: right hand}

        Returns:
            string: gesture str(1) that was shown by this participant with this hand if any, empty string otherwise
        """
        g = ''
        if (participant_id in self.match_gestures) and (turn_num in self.match_gestures[participant_id]):
            if hand == Actor.PLAYER_LEFT_HAND_ID:
                g = self.match_gestures[participant_id][turn_num]['gLH']
            elif hand == Actor.PLAYER_RIGHT_HAND_ID:
                g = self.match_gestures[participant_id][turn_num]['gRH']
        return g

    def get_next_participant_id(self) -> int:
        """Return next free ID for a participant (normally in [1..8] range).

        Returns:
            int: next free ID
        """
        return len(self.participant_list) + 1

    def get_next_monster_id(self) -> int:
        """Return next free ID for a monster (normally in [101..] range).

        Returns:
            int: next free ID
        """
        return self.DATA_MONSTER_ID_OFFSET + len(self.monster_list) + 1

    def get_actor_by_id(self, actor_id: int, search_alive_only: bool = True) -> P | M | None:
        """Return an instance of SpellBook-specific subclass of Actor class.

        Arguments:
            actor_id (int): actor ID, can be participant_id, hand_id, banked summon ID or monster_id.
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: an instance of Spellbook-specific Participant or Monster class.
        """
        target: P | M | None = None
        if actor_id in self.get_ids_participants(search_alive_only):
            target = self.get_participant_by_id(actor_id, search_alive_only)
        elif actor_id in self.get_ids_monsters(search_alive_only):
            target = self.get_monster_by_id(actor_id, search_alive_only)
        elif actor_id in self.get_ids_hands(search_alive_only):
            target = self.get_monster_by_turn_and_hand(self.current_turn, actor_id, search_alive_only)
        # Delay Effect: a banked summon ID is the monster the participant's banked summon makes this turn
        elif actor_id in self.get_ids_banked_summons(search_alive_only):
            target = self.get_monster_by_turn_and_hand(self.current_turn, actor_id, search_alive_only)
        return target

    def require_actor(self, actor_id: int, search_alive_only: bool = True) -> P | M:
        """Return an actor that must exist.

        Arguments:
            actor_id (int): actor ID, can be participant_id, hand_id, banked summon ID or monster_id
            (a hand ID resolves to the monster summoned from that hand this turn, a banked summon ID to the
            monster the participant's banked summon makes this turn).
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: an instance of Spellbook-specific Participant or Monster class.
        """
        actor = self.get_actor_by_id(actor_id, search_alive_only)
        if actor is None:
            raise LookupError(f'No actor with ID {actor_id}')
        return actor

    def get_ids_targets(self, search_alive_only: bool = True) -> list[int]:
        """Return a list of all viable target IDs.

        Arguments:
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            list: a list of integer IDs.
        """
        return (
            self.get_ids_participants(search_alive_only)
            + self.get_ids_hands(search_alive_only)
            + self.get_ids_banked_summons(search_alive_only)
            + self.get_ids_monsters(search_alive_only)
        )

    def get_ids_participants(self, search_alive_only: bool = True) -> list[int]:
        """Return a list of all viable IDs of participants.

        Arguments:
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            list: a list of integer IDs.
        """
        plist = []
        for p in self.participant_list:
            if (not search_alive_only) or (search_alive_only and p.is_alive):
                plist.append(p.id)
        return plist

    def get_ids_opponents(self, participant_id: int, search_alive_only: bool = True) -> list[int]:
        """Return a list of all viable IDs of opponents.

        i.e. participants with different team number than submitted participant.

        Arguments:
            participant_id (int):  a participant that wants to know IDs of their opponents
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            list: a list of integer IDs.
        """
        team_member = self.get_participant_by_id(participant_id)
        olist = []
        if team_member is not None:
            team_id = team_member.team_id
            for p in self.participant_list:
                if p.team_id != team_id:
                    if (not search_alive_only) or (search_alive_only and p.is_alive):
                        olist.append(p.id)
        return olist

    def get_rng(self, purpose: str, *parts: int) -> random.Random:
        """Return a seeded random generator for one random decision.

        The same match data and the same arguments always give the same generator,
        so a match replays with the same results.

        Arguments:
            purpose (str): what the decision is for, f.e. 'confusion'; used only when match_seed is set
            parts (int): values that tell this decision apart, f.e. match ID, turn number, participant ID

        Returns:
            object: random.Random instance
        """
        if self.match_seed is None:
            # No seed: the old formula, the sum of the parts. Kept so that matches started
            # without a seed replay with the same results.
            return random.Random(sum(parts))
        else:
            # Seeded match: the seed, the purpose and every part as one string,
            # so that each decision gets its own sequence. A str seed uses all of its bits.
            return random.Random(str(self.match_seed) + ':' + purpose + ':' + ':'.join(str(p) for p in parts))

    def get_random_actor_id(self, participant_id: int, search_alive_only: bool = True) -> int:
        """Return an ID of a randomly-selected actor.

        Arguments:
            participant_id (int):  a participant that wants to know IDs of their opponents
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            integer: opponent's ID
        """
        # we can assume there are actors in the game, so the .choice() argument is never empty
        return self.get_rng('actor', self.match_id, self.current_turn, participant_id).choice(
            self.get_ids_participants(search_alive_only) + self.get_ids_monsters(search_alive_only)
        )

    def get_random_opponent_id(self, participant_id: int) -> int:
        """Return an ID of a randomly-selected opponent.

        Arguments:
            participant_id (int): a participant that wants to know ID of their random opponent

        Returns:
            integer: opponent's ID
        """
        opp_list = self.get_ids_opponents(participant_id)
        # most likely this is an unneccesary check, since if there are no opponents, the game is already over
        # but just to be on the the safe side let's keep it for now...
        if opp_list:
            return self.get_rng('opponent', self.match_id, self.current_turn, participant_id).choice(opp_list)
        else:
            # target Nobody
            return 0

    def get_ids_hands(self, search_alive_only: bool = True) -> list[int]:
        """Return a list of all viable IDs of participants' hands.

        Arguments:
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            list: a list of integer IDs.
        """
        hlist = []
        for p in self.participant_list:
            if (not search_alive_only) or (search_alive_only and p.is_alive):
                hlist.append(p.lh_id)
                hlist.append(p.rh_id)
        return hlist

    def get_ids_banked_summons(self, search_alive_only: bool = True) -> list[int]:
        """Return a list of the banked summon IDs of participants.

        A banked summon ID is the target for the monster that the participant's banked summon spell (Delay Effect)
        makes on the turn it is fired. On any other turn nothing answers to it.

        Arguments:
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            list: a list of integer IDs.
        """
        blist = []
        for p in self.participant_list:
            if (not search_alive_only) or (search_alive_only and p.is_alive):
                blist.append(p.banked_summon_id)
        return blist

    def get_ids_monsters(self, search_alive_only: bool = True, monster_type: int = 0) -> list[int]:
        """Return a list of all viable IDs of monsters.

        Arguments:
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.
            monster_type (int, optional): requested monster type. For Warlocks it would be in range [1..6]

        Returns:
            A list of integer IDs.
        """
        mlist = []
        for m in self.monster_list:
            if monster_type == 0 or m.monster_type == monster_type:
                if (not search_alive_only) or (search_alive_only and m.is_alive):
                    mlist.append(m.id)
        return mlist

    def get_participant_by_id(self, participant_id: int, search_alive_only: bool = True) -> P | None:
        """Return an instance of SpellBook-specific subclass of Participant class.

        Arguments:
            participant_id (int): ID of participant
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: An instance of a SpellBook-specific subclass of Participant class.
        """
        for p in self.participant_list:
            if p.id == participant_id:
                if (not search_alive_only) or (search_alive_only and p.is_alive):
                    return p
                else:
                    break
        return None

    def require_participant(self, participant_id: int, search_alive_only: bool = True) -> P:
        """Return a participant that must exist (a caster, an ID taken from the participant list).

        Arguments:
            participant_id (int): ID of participant
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: An instance of a SpellBook-specific subclass of Participant class.
        """
        participant = self.get_participant_by_id(participant_id, search_alive_only)
        if participant is None:
            raise LookupError(f'No participant with ID {participant_id}')
        return participant

    def get_monster_by_id(self, monster_id: int, search_alive_only: bool = True) -> M | None:
        """Return an instance of SpellBook-specific subclass of Monster object.

        Arguments:
            monster_id (int): ID of monster
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: An instance of a SpellBook-specific subclass of Monster class.
        """
        for m in self.monster_list:
            if m.id == monster_id:
                if (not search_alive_only) or (search_alive_only and m.is_alive):
                    return m
                else:
                    break
        return None

    def require_monster(self, monster_id: int, search_alive_only: bool = True) -> M:
        """Return an instance of SpellBook-specific subclass of Monster object.

        Arguments:
            monster_id (int): ID of monster
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: An instance of a SpellBook-specific subclass of Monster class.
        """
        monster = self.get_monster_by_id(monster_id, search_alive_only)
        if monster is None:
            raise LookupError(f'No monster with ID {monster_id}')
        return monster

    def get_monster_by_turn_and_hand(self, turn_num: int, hand_id: int, search_alive_only: bool = True) -> M | None:
        """Return a monster that must exist (an ID taken from the monster list).

        This is used if the monster is summoned this turn, and it was originally targeted by hand ID
        (or by banked summon ID, for the monster a fired banked summon makes).

        Arguments:
            turn_num (int): the number of the turn
            hand_id (int): id of the hand used to summon, or the summoner's banked summon ID
            search_alive_only (bool, optional): flag to search only for alive actors or for all actors.

        Returns:
            object: An instance of a SpellBook-specific subclass of Monster class.
        """
        for m in self.monster_list:
            if (m.summoner_hand_id == hand_id) and (m.turn_created == turn_num):
                if (not search_alive_only) or (search_alive_only and m.is_alive):
                    return m
                else:
                    break
        return None

    # SET functions

    def set_match_status_ongoing(self) -> None:
        """Update current match status to ongoing."""
        self.match_status = self.MATCH_STATUS_ONGOING

    def set_match_status_finished(self) -> None:
        """Update current match status to finished."""
        self.match_status = self.MATCH_STATUS_FINISHED

    def set_current_turn(self, turn_num: int) -> None:
        """Update current turn number.

        Arguments:
            turn_num (int): turn number
        """
        self.current_turn = turn_num

    def set_destroy_monster_now_by_id(self, monster_id: int) -> None:
        """Mark monster as dead.

        Arguments:
            monster_id (int): monster ID
        """
        for m in self.monster_list:
            if m.is_alive and (m.id == monster_id):
                m.is_alive = False
                m.turn_destroyed = self.current_turn
                break

    def set_destroy_monster_before_attack_by_id(self, monster_id: int) -> None:
        """Flag monster to die this turn before attacks.

        We do not kill them right away as they still might be a target of another spell or interact somehow.

        Arguments:
            monster_id (int): monster ID
        """
        if monster_id in self.get_ids_monsters():
            m = self.get_monster_by_id(monster_id)
            if m is not None:
                m.set_destroy_before_attack()
        elif monster_id in self.get_ids_hands():
            m = self.get_monster_by_turn_and_hand(self.current_turn, monster_id)
            if m is not None:
                m.set_destroy_before_attack()
        elif monster_id in self.get_ids_banked_summons():
            m = self.get_monster_by_turn_and_hand(self.current_turn, monster_id)
            if m is not None:
                m.set_destroy_before_attack()

    def set_destroy_actor_eot_by_id(self, actor_id: int) -> None:
        """Flag actor to die in the end of the turn.

        They still get to attack or do something else.

        Arguments:
            actor_id (int): actor ID
        """
        for participant_id in self.get_ids_participants():
            if participant_id == actor_id:
                p = self.get_participant_by_id(participant_id)
                if p is not None:
                    p.set_destroy_eot()
                return

        for monster_id in self.get_ids_monsters():
            if monster_id == actor_id:
                m = self.get_monster_by_id(monster_id)
                if m is not None:
                    m.set_destroy_eot()
                return

        for hand_id in self.get_ids_hands():
            if hand_id == actor_id:
                m = self.get_monster_by_turn_and_hand(self.current_turn, hand_id)
                if m is not None:
                    m.set_destroy_eot()
                return

        for banked_summon_id in self.get_ids_banked_summons():
            if banked_summon_id == actor_id:
                m = self.get_monster_by_turn_and_hand(self.current_turn, banked_summon_id)
                if m is not None:
                    m.set_destroy_eot()
                return

    def set_gestures(self, participant_id: int, turn_num: int, gesture_lh: str, gesture_rh: str) -> None:
        """Save gestures made by participant_id on turn_num.
        99% of time you need to use add_gestures() instead, unless you really need to modify previously added gestures.

        Arguments:
            participant_id (int): participant ID
            turn_num (int): turn number
            gesture_lh (string): left hand gesture
            gesture_rh (string): right hand gesture
        """
        g = {
            'gLH': gesture_lh,
            'gRH': gesture_rh,
        }

        if participant_id in self.match_gestures:
            self.match_gestures[participant_id].update({turn_num: g})

    def kill_monsters_before_attack(self) -> None:
        """Set is_alive to False for monsters marked to be destroyed before attack phase."""
        for m in self.monster_list:
            if m.is_alive and m.destroy_before_attack:
                m.is_alive = False
                m.turn_destroyed = self.current_turn
                self.add_log_entry(self.LOG_ACTOR_DEATH, 'resultActorDies', actor_id=m.id)

    def kill_monsters_eot(self) -> None:
        """Set is_alive to False for monsters marked to be destroyed in the end of turn."""
        for m in self.monster_list:
            if m.is_alive and (m.hp <= 0 or m.destroy_eot):
                m.is_alive = False
                m.turn_destroyed = self.current_turn
                self.add_log_entry(self.LOG_ACTOR_DEATH, 'resultActorDies', actor_id=m.id)

    def kill_participants_eot(self) -> None:
        """Set is_alive to False for participants marked to be destroyed in the end of turn."""
        for p in self.participant_list:
            if p.is_alive and (p.hp <= 0 or p.destroy_eot):
                p.is_alive = False
                p.turn_destroyed = self.current_turn
                self.add_log_entry(self.LOG_ACTOR_DEATH, 'resultActorDies', actor_id=p.id)

    def check_match_end_eot(self) -> None:
        """End of Turn check for match end.

        Match end is triggered and match status is updated if all alive players belong to the same team.
        """
        # Make a list to flag teams still present in the match
        # max 8 teams, tlist[0] and tlist[9] are placeholders
        tlist = [0] * self.DATA_HAND_ID_OFFSET
        for p in self.participant_list:
            if p.is_alive:
                tlist[p.team_id] = 1

        # If more than one team left, do nothing.

        # If only one team left, get team ID, then get participant names,
        # and log names of all participants (even dead) of the team.
        if sum(tlist) == 1:
            team_won = -1
            for i in range(len(tlist)):
                if tlist[i] == 1:
                    team_won = i
                    break
            if team_won >= 0:
                for p in self.participant_list:
                    if p.team_id == team_won:
                        self.add_log_entry(self.LOG_VICTORY_AND_DRAW, 'resultActorVictorious', actor_id=p.id)
            self.set_match_status_finished()

        # If no teams left, declare a draw.
        elif sum(tlist) == 0:
            self.add_log_entry(self.LOG_VICTORY_AND_DRAW, 'resultDraw')
            self.set_match_status_finished()

    def give_single_attack_order(self, m: M, attack_id: int) -> None:
        """Process single attack order for a single monster.

        Arguments:
            m (object): an instance of SpellBook-specific Monster-inherited class
            attack_id (int): ID of attack target (from Orders)
        """
        target: P | M | None = None
        attack_id_prev = m.attack_id
        order_counted = False
        # If there are no orders this turn
        if attack_id == -1:
            # if there are no orders from previous turn as well
            # choose random opponent as a target.
            if attack_id_prev == -1:
                attack_id = self.get_random_opponent_id(m.controller_id)
                # get random opponent returns only participants
                target = self.get_participant_by_id(attack_id)
            # else take orders from previous turn.
            else:
                attack_id = attack_id_prev
                target = self.get_actor_by_id(attack_id, search_alive_only=self.ATTACK_TARGET_ALIVE_ONLY)
        # else (if there are orders this turn)
        else:
            # Try to find requested target among valid targets
            if attack_id == 0:
                order_counted = True
            else:
                target = self.get_actor_by_id(attack_id, search_alive_only=self.ATTACK_TARGET_ALIVE_ONLY)
                if target is not None:
                    # Update attack_id (useful if target was hand)
                    attack_id = target.id
                    order_counted = True
                else:
                    # If target not found, redirect to nobody
                    attack_id = 0
        # save updated target
        m.attack_id = attack_id

        # log report if a valid order was given
        if order_counted:
            if target is None:
                target_id = 0
            else:
                target_id = target.id
            self.add_log_entry(
                self.LOG_ATTACK_AND_SPECIALS,
                'attackOrder',
                actor_id=m.controller_id,
                target_id=m.id,
                attack_id=target_id,
            )

    def give_attack_orders(self, match_orders: 'Orders') -> None:
        """Process portion of turn Orders related to attacks.

        Arguments:
            match_orders (object): an instance of Spellbook-specific Orders-inherited class, match orders
        """
        search_alive_only = True
        # checking all attack orders for participants acting this turn
        for participant_id in self.get_ids_participants_active():
            player_orders = match_orders.search_orders(self.match_id, self.current_turn, participant_id)
            if player_orders is None:
                continue
            if player_orders.attack_orders:
                for order_id in player_orders.attack_orders:
                    m = None
                    # trying to locate the object this order belongs to among monsters
                    if order_id in self.get_ids_monsters(search_alive_only):
                        m = self.get_monster_by_id(order_id)
                    # trying to locate the object this order belongs to among new summons
                    elif order_id in self.get_ids_hands(search_alive_only):
                        m = self.get_monster_by_turn_and_hand(self.current_turn, order_id)
                    # ... or among monsters made by a banked summon fired this turn
                    elif order_id in self.get_ids_banked_summons(search_alive_only):
                        m = self.get_monster_by_turn_and_hand(self.current_turn, order_id)
                    # if object found, check check if order source is correct
                    # ignore orders that do not come from anyone other than monster controller
                    if m and (m.controller_id == participant_id):
                        attack_id = player_orders.attack_orders[order_id]
                        self.give_single_attack_order(m, attack_id)

    def get_log_entry_template(self) -> dict:
        """Return a log entry dictionary template.

        Returns:
            dict: log entry dictionary template
        """
        log_entry = {
            'log_id': 0,
            'match_id': 0,
            'turn_num': 0,
            'str_type': 0,
            'str_code': '',
            'actor_id': 0,
            'pronoun_owner_id': 0,
            'target_id': 0,
            'spell_id': 0,
            'attack_id': 0,
            'damage_amount': 0,
            'hand_type': 0,
            'tmpstr': '',
        }
        return log_entry

    def add_log_entry(
        self,
        str_type: int,
        str_code: str,
        actor_id: int = 0,
        pronoun_owner_id: int = 0,
        target_id: int = 0,
        spell_id: int = 0,
        attack_id: int = 0,
        damage_amount: int = 0,
        hand_type: int = 0,
        tmpstr: str = '',
    ) -> None:
        """Log a game action.

        Arguments:
            str_type (int): type of action
            str_code (string): code to fetch unformatted string from localization files
            actor_id (int): ID of actor related to the action (i.e. caster of a spell)
            pronoun_owner_id (int, optional): pronoun owner ID
            target_id (int, optional): target ID
            spell_id (int, optional): spell ID
            attack_id (int, optional): ID of attack target
            damage_amount (int, optional): amount of damage dealt
            hand_type (int, optional): hand type {1: left, 2: right}
            tmpstr (str, optional): a string, for edge cases
        """
        log_entry = self.get_log_entry_template()
        log_entry['log_id'] = len(self.match_log)
        log_entry['match_id'] = self.match_id
        log_entry['turn_num'] = self.current_turn
        log_entry['str_type'] = str_type
        log_entry['str_code'] = str_code
        log_entry['actor_id'] = actor_id
        log_entry['pronoun_owner_id'] = pronoun_owner_id
        log_entry['target_id'] = target_id
        log_entry['spell_id'] = spell_id
        log_entry['attack_id'] = attack_id
        log_entry['damage_amount'] = damage_amount
        log_entry['hand_type'] = hand_type
        log_entry['tmpstr'] = tmpstr

        self.match_log.append(log_entry)

    # OUTPUT functions

    def init_text_vars(
        self,
        text_strings_loc: dict,
        spell_names_loc: dict,
        effect_names_loc: dict,
        monster_names_loc: dict,
        monster_classes_loc: dict[int, str],
    ) -> None:
        """Import localized text string patterns (for user's language).

        Patterns would later be formatted and used to display in-game messages.

        It shuffles imported localized monster names using match_id (and match_seed, if set)
        as a seed, so that for each match order of names is different,
        but it is always the same if loading the same match data.

        Arguments:
            text_strings_loc (dict): text strings patterns
            spell_names_loc (dict): spell names
            effect_names_loc (dict): effect names
            monster_names_loc (dict): list of names for each monster_type
            monster_classes_loc (dict): monster class names
        """
        self.text_strings = text_strings_loc
        self.spell_names = spell_names_loc
        self.effect_names = effect_names_loc

        for monster_type in monster_names_loc:
            self.monster_names[monster_type] = monster_names_loc[monster_type]
            self.monster_name_codes[monster_type] = [*range(len(monster_names_loc[monster_type]))]
            self.get_rng('names', self.match_id).shuffle(self.monster_name_codes[monster_type])

        for monster_type in monster_classes_loc:
            self.monster_classes[monster_type] = monster_classes_loc[monster_type]

    def match_init_output(self, spellbook_code: str, lang_code: str) -> None:
        """Process match_data and transform stuff.

        Transform match_log, gesture history and actors statuses,
        taking into account point-of-view visibility,
        user language locale and match spellbook,
        into text strings for output.

        Arguments:
            spellbook_code (str): selected spellbook code, f.e. "Warlocks"
            lang_code (str): code of the language to use for rendering (f.e. 'en')
        """
        # Init text strings
        core_name = 'spellweavers.core.'
        lib_name = 'spellweavers.' + spellbook_code.lower() + '.'

        """
        We load common text strings from respective lang file, f.e. loc_common_en.

        We load text strings from spellbook land file, f.e.:
        from loc_warlocks_en import warlocks_text_strings_en,
                                    warlocks_spell_names_en,
                                    warlocks_spell_effects_en,
                                    warlocks_monster_names_en,
                                    warlocks_monster_classes_en
        """

        module_name = lib_name + 'loc_' + spellbook_code.lower() + '_' + lang_code.lower()
        sb_code_l = spellbook_code.lower()
        common_text_strings = import_name(
            core_name + 'loc_common_' + lang_code.lower(), 'common_text_strings_' + lang_code
        )
        spellbook_text_strings = import_name(module_name, sb_code_l + '_text_strings_' + lang_code)
        spellbook_spell_names = import_name(module_name, sb_code_l + '_spell_names_' + lang_code)
        spellbook_spell_effects = import_name(module_name, sb_code_l + '_spell_effects_' + lang_code)
        spellbook_monster_names = import_name(module_name, sb_code_l + '_monster_names_' + lang_code)
        spellbook_monster_classes = import_name(module_name, sb_code_l + '_monster_classes_' + lang_code)
        self.init_text_vars(
            common_text_strings | spellbook_text_strings,
            spellbook_spell_names,
            spellbook_spell_effects,
            spellbook_monster_names,
            spellbook_monster_classes,
        )

    def get_log_string_by_log_id(self, log_id: int, turn_num: int, pov_id: int) -> str:
        """Format and output a log entry.

        This is a placeholder that should be reworked for future front-end implementation.

        Arguments:
            log_id (int): log entry ID
            turn_num (int): turn number
            pov_id (int): ID of participant to output for

        Returns:
            string: formatted log string
        """
        log_entry = self.match_log[log_id]

        # Gestures and cast lines follow the ruleset's visibility rules: a viewer who cannot see
        # the actor's gestures this turn does not see their spells being cast either. Results are always shown.
        if log_entry['str_type'] == self.LOG_GESTURE or log_entry['str_type'] == self.LOG_SPELLCAST:
            print_flag = self.check_gesture_visibility(turn_num, log_entry['actor_id'], pov_id)
        else:
            print_flag = True

        if print_flag:
            strt = self.get_text_strings_by_code(log_entry['str_code'])
            if strt:
                actor_name = self.get_name_by_id(log_entry['actor_id'])
                target_name = self.get_name_by_id(log_entry['target_id'])
                attack_name = self.get_name_by_id(log_entry['attack_id'])
                if log_entry['spell_id']:
                    spell_name = self.spell_names[log_entry['spell_id']]
                else:
                    spell_name = ''
                hand_name = ''
                if log_entry['hand_type'] == Actor.PLAYER_LEFT_HAND_ID:
                    hand_name = self.get_text_strings_by_code('nameLeftHand')
                elif log_entry['hand_type'] == Actor.PLAYER_RIGHT_HAND_ID:
                    hand_name = self.get_text_strings_by_code('nameRightHand')
                a = self.get_actor_by_id(log_entry['pronoun_owner_id'], search_alive_only=False)
                if a is not None:
                    actor_gender = a.gender
                    pronoun1form1_code = self.get_pronoun_code(actor_gender, self.PRONOUN_FORM_SUB)
                    pronoun1form1_text = self.get_text_strings_by_code(pronoun1form1_code)
                    pronoun1form2_code = self.get_pronoun_code(actor_gender, self.PRONOUN_FORM_OBJ)
                    pronoun1form2_text = self.get_text_strings_by_code(pronoun1form2_code)
                    pronoun1form3_code = self.get_pronoun_code(actor_gender, self.PRONOUN_FORM_DP)
                    pronoun1form3_text = self.get_text_strings_by_code(pronoun1form3_code)
                    pronoun1form4_code = self.get_pronoun_code(actor_gender, self.PRONOUN_FORM_IP)
                    pronoun1form4_text = self.get_text_strings_by_code(pronoun1form4_code)
                else:
                    pronoun1form1_text = ''
                    pronoun1form2_text = ''
                    pronoun1form3_text = ''
                    pronoun1form4_text = ''

                strf = strt.format(
                    name=actor_name,
                    pronoun1form1=pronoun1form1_text,
                    pronoun1form2=pronoun1form2_text,
                    pronoun1form3=pronoun1form3_text,
                    pronoun1form4=pronoun1form4_text,
                    targetname=target_name,
                    spellname=spell_name,
                    attackname=attack_name,
                    damage=log_entry['damage_amount'],
                    handname=hand_name,
                    tmpstr=log_entry['tmpstr'],
                )
                return strf
        return ''

    def get_log_entries_by_turn(self, turn_num: int) -> list[dict]:
        """Filter match log for turn_num.

        Arguments:
            turn_num (int): turn number

        Returns:
            list: match log subset
        """
        elist = []
        for entry in self.match_log:
            if entry['turn_num'] == turn_num:
                elist.append(entry)

        return elist

    def log_match_history(self, pov_id: int) -> None:
        """Log match history to log buffer.

        Arguments:
            pov_id (int): ID of participant to output for
        """
        if self.get_match_status_finished():
            last_turn = self.current_turn + 1
        else:
            last_turn = self.current_turn

        for turn_num in range(0, last_turn):
            self.log.append(self.get_text_strings_by_code('turnNum').format(tmpstr=turn_num))
            turn_log = self.get_log_entries_by_turn(turn_num)
            for entry in turn_log:
                output_string = self.get_log_string_by_log_id(entry['log_id'], turn_num, pov_id)
                if output_string:
                    self.log.append(output_string)
            self.log.append('')

    def log_actor_statuses(self, pov_id: int) -> None:
        """Log actor statuses to log buffer.

        Arguments:
            pov_id (int): ID of participant to output for
        """
        tstr = ''
        for i in range(0, self.current_turn + 1):
            tstr += str(i % 10)
        spaced_gesture_history = True
        for participant_id in self.get_ids_participants(search_alive_only=False):
            self.log.append(self.get_status_string_actor_by_id(participant_id))
            self.log.append(self.get_text_strings_by_code('statusTurn') + tstr)
            self.log.append(
                self.get_text_strings_by_code('statusLH')
                + 'B'
                + self.get_gesture_history(participant_id, Actor.PLAYER_LEFT_HAND_ID, spaced_gesture_history, pov_id)
            )
            self.log.append(
                self.get_text_strings_by_code('statusRH')
                + 'B'
                + self.get_gesture_history(participant_id, Actor.PLAYER_RIGHT_HAND_ID, spaced_gesture_history, pov_id)
            )
            self.log.append('')

        for monster_id in self.get_ids_monsters():
            self.log.append(self.get_status_string_actor_by_id(monster_id))

    def create_participant(self, player_id: int, player_gender: int, player_name: str, team_id: int) -> P:
        """Create an instance of Participant-inherited class.

        Arguments:
            player_id (int): a user ID to link game profile to in-match participant ID
            player_gender (int): player gender (for pronouns)
            player_name (string): player name to display
            team_id (int): participant's team ID for the match

        Returns:
            An instance of DefaultParticipant class.
        """
        raise NotImplementedError

    def get_name_by_id(self, actor_id: int, search_hands: bool = False) -> str:
        """Return a string with actor's name for correct actor IDs.

        Arguments:
            actor_id (int): actor ID, can be participant_id or monster_id.
            search_hands (bool): flag to include hands IDs to search.

        Returns:
            string: actor's name or 'nobody' in appropriate locale
        """
        raise NotImplementedError

    def get_ids_participants_active(self) -> list[int]:
        """Get list of participants that are active this turn.

        Returns:
            list: integer IDs of participants
        """
        raise NotImplementedError

    def get_gesture_filtered(
        self,
        participant_id: int,
        turn_num: int,
        hand: int,
        respect_antispell: bool = True,
        respect_spaces: bool = False,
        pov_id: int = -1,
    ) -> str:
        """Return the gesture for this participant and this turn and hand, as a viewer sees it.

        Arguments:
            participant_id (int): ID of the participant who made the gesture
            turn_num (int): the number of the turn
            hand (int): {1: left hand, 2: right hand}
            respect_antispell (bool, optional): flag to replace AntiSpelled gestures with '-'
            respect_spaces (bool, optional): flag for using spaces instead of missing gestures
            pov_id (int, optional): ID of participant to output for

        Returns:
            string: the gesture str(1); '?' if pov_id cannot see it; '-' on an antispelled turn if respect_antispell;
                for a turn without gestures '' (' ' if respect_spaces, '-' if also antispelled and respect_antispell)
        """
        raise NotImplementedError

    def get_gesture_history(
        self, participant_id: int, hand: int, respect_spaces: bool = False, pov_id: int = -1
    ) -> str:
        """Return all gestures shown by this participant with this hand.

        Note that on some turns a participant might not have made any gestures,
        and depending on 'spaced' flag we either ignore these turns (if this string is used to match spells)
        or add ' ' (if this string is used for user output / turn log).

        Arguments:
            participant_id (int): ID of the participant who made the gesture
            hand (int): {1: left hand, 2: right hand}
            respect_spaces (bool, optional): flag for using spaces instead of missing gestures
            pov_id (int, optional): ID of participant to output for

        Returns:
            string: gesture history string that was shown by this participant with this hand if any, empty string
                otherwise
        """
        raise NotImplementedError

    def get_gesture_history_reversed_for_matching(
        self, participant_id: int, hand: int, max_spell_length: int, pov_id: int = -1
    ) -> str:
        """Return all gestures shown by this participant with this hand.

        Note that on some turns a participant might not have made any gestures,
        and depending on 'spaced' flag we either ignore these turns (if this string is used to match spells)
        or add ' ' (if this string is used for user output / turn log).

        Arguments:
            participant_id (int): ID of the participant who made the gesture
            hand (int): {1: left hand, 2: right hand}
            max_spell_length (int): max spell length defined by the spellbook
            pov_id (int, optional): ID of participant to output for

        Returns:
            string: gesture history string that was shown by this participant with this hand if any, empty string
                otherwise
        """
        raise NotImplementedError

    def get_status_string_actor_by_id(self, actor_id: int, turn_num: int = 0) -> str:
        """Return a string with actor status.

        Including name, HP, effects,
        controller and attack target (for monsters), etc.

        This is a placeholder that should be reworked for future front-end implementation.

        Arguments:
            actor_id (int): actor ID
            turn_num (int): turn number

        Returns:
            string: a string with actor's status
        """
        raise NotImplementedError

    def check_gesture_visibility(self, turn_num: int, participant_id: int, pov_id: int) -> bool:
        """Check visibility between two participants.

        Arguments:
            turn_num (int): turn number
            participant_id (int): ID of the participant who made the gesture
            pov_id (int): ID of participant to output for

        Returns:
            bool: True for visible gesture, False otherwise
        """
        raise NotImplementedError
