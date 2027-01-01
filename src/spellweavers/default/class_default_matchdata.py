from typing import TYPE_CHECKING, Final

if TYPE_CHECKING:
    from spellweavers.default.class_default_orders import DefaultOrders

from spellweavers.core.class_actor import Actor
from spellweavers.core.class_matchdata import ActorStatus, MatchData
from spellweavers.default.class_default_actor import DefaultActor, DefaultMonster, DefaultParticipant
from spellweavers.default.class_default_spellbook import DefaultSpellBook


class DefaultMatchData(MatchData[DefaultParticipant, DefaultMonster]):
    """Expands MatchData with Bartle's rules' data.

    turns_info (dictionary): with additional info about each turn, described in get_turn_info_template()
    hand_id_offset (int): offset that is used to calculate hand IDs [11,12,21,22,31,32,..]
    monster_id_offset (int): offset that is used to calculate monster IDs [101,102,...]
    permanent_duration (int): a constant that is used to mark permanent spells
    """

    # Under Bartle's rules, a player ordered to stab themselves decides against it
    STAB_SELF_ALLOWED = False

    MONSTER_TYPE_GOBLIN: Final[int] = 1
    MONSTER_TYPE_OGRE: Final[int] = 2
    MONSTER_TYPE_TROLL: Final[int] = 3
    MONSTER_TYPE_GIANT: Final[int] = 4
    MONSTER_TYPE_FIREELEM: Final[int] = 5
    MONSTER_TYPE_ICEELEM: Final[int] = 6

    DATA_PERMANENT_DURATION: Final[int] = 9999

    TURN_TYPE_NORMAL: Final[int] = 1
    TURN_TYPE_HASTED: Final[int] = 2
    TURN_TYPE_TIMESTOPPED: Final[int] = 3

    participant_class = DefaultParticipant
    monster_class = DefaultMonster
    spellbook_class = DefaultSpellBook

    def __init__(self, match_id: int, match_seed: int | None = None) -> None:
        """Init match data.

        Arguments:
            match_id (int): match ID
            match_seed (int | None, optional): secret per-match seed, see MatchData.get_rng()
        """
        super().__init__(match_id, match_seed)

        self.turns_info: dict[int, dict[str, int]] = {}
        self.turns_info[0] = self.get_turn_info_template()
        self.turns_info[1] = self.get_turn_info_template()

        self.monster_types = {
            1: {
                'start_hp': 1,
                'max_hp': 1,
                'attack_damage': 1,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            2: {
                'start_hp': 2,
                'max_hp': 2,
                'attack_damage': 2,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            3: {
                'start_hp': 3,
                'max_hp': 3,
                'attack_damage': 3,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            4: {
                'start_hp': 4,
                'max_hp': 4,
                'attack_damage': 4,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            5: {
                'start_hp': 3,
                'max_hp': 3,
                'attack_damage': 3,
                'damage_type': DefaultActor.DAMAGE_TYPE_FIRE,
                'attack_all': True,
                'initial_effects': {'ResistHeat': self.DATA_PERMANENT_DURATION},
            },
            6: {
                'start_hp': 3,
                'max_hp': 3,
                'attack_damage': 3,
                'damage_type': DefaultActor.DAMAGE_TYPE_ICE,
                'attack_all': True,
                'initial_effects': {'ResistCold': self.DATA_PERMANENT_DURATION},
            },
        }
        self.mindspell_effects = self.spellbook_class().get_effects_by_tag('mindspell')

    def get_turn_info_template(self) -> dict:
        """Return a template for turn info.

        Returns:
            dict: a template for turn info
        """
        return {'turn_type': self.TURN_TYPE_NORMAL, 'fire_storms': 0, 'ice_storms': 0, 'elementals_clash': 0}

    # INIT and ADD functions

    def create_participant(
        self, player_id: int, player_gender: int, player_name: str, team_id: int
    ) -> DefaultParticipant:
        """Create an instance of Participant-inherited class.

        Arguments:
            player_id (int): a user ID to link game profile to in-match participant ID
            player_gender (int): player gender (for pronouns)
            player_name (string): player name to display
            team_id (int): participant's team ID for the match

        Returns:
            An instance of DefaultParticipant class.
        """
        start_turn = 1
        new_participant = self.participant_class(
            player_id, player_gender, player_name, team_id, start_turn, self.DATA_PERMANENT_DURATION
        )
        new_participant.mindspell_effects = self.mindspell_effects
        return new_participant

    def create_monster(
        self,
        controller_id: int,
        monster_type: int,
        summoner_id: int,
        summoner_hand_id: int,
        summon_turn: int,
        gender: int,
    ) -> DefaultMonster:
        """Create an instance of Monster-inherited class.

        Arguments:
            controller_id (int): ID of the participant that controls the monster
            monster_type (int): monster type
            summoner_id (int): ID of the participant that summoned the monster
            summoner_hand_id (int): ID of the hand that was used to summon monster
            summon_turn (int): the number of turn when the monster was summoned
            gender (int): gender for pronouns {0: they/them/their, 1: she/her/hers, 2: he/him/his}

        Returns:
            An instance of DefaultMonster class.
        """
        if monster_type in self.monster_types:
            new_monster = self.monster_class(
                self.monster_types,
                controller_id,
                monster_type,
                summoner_id,
                summoner_hand_id,
                summon_turn,
                gender,
                self.current_turn,
                self.DATA_PERMANENT_DURATION,
            )
        else:
            raise ValueError(f'Unknown monster type: {monster_type}')

        new_monster.mindspell_effects = self.mindspell_effects
        return new_monster

    # GET functions

    def get_status_actor_by_id(self, actor_id: int, turn_num: int | None = None) -> ActorStatus | None:
        """Return an actor's status as data.

        Arguments:
            actor_id (int): actor ID
            turn_num (int, optional): turn number for the effects and the banked spell, None for the current turn

        Returns:
            dict: the actor's status, see ActorStatus; None if there is no such actor
        """
        if turn_num is None:
            turn_num = self.current_turn

        a: DefaultMonster | DefaultParticipant | None = self.get_actor_by_id(actor_id, False)
        if a is None:
            return None

        status: ActorStatus = {
            'id': actor_id,
            'name': self.get_name_by_id(actor_id),
            'hp': a.hp,
            'is_alive': bool(a.is_alive),
            'has_surrendered': False,
            'effects': {},
            'delayed_spell_id': None,
            'controller_id': None,
            'attack_id': None,
        }

        # This is temporary safeguard for situations
        # when effects or states are not recorded for a specific turn
        # Which normally should not happen
        if turn_num in a.effects:
            for code, turns_left in a.effects[turn_num].items():
                if turns_left > 0:
                    status['effects'][code] = turns_left

        if isinstance(a, DefaultParticipant):
            status['has_surrendered'] = not a.is_alive and a.turn_surrendered > -1
            if turn_num in a.effects:
                delayed_spell = a.get_delayed_spell(turn_num)
                if delayed_spell is not None:
                    status['delayed_spell_id'] = delayed_spell['id']
        elif a.controller_id:
            status['controller_id'] = a.controller_id
            status['attack_id'] = a.attack_id

        return status

    def get_status_string_actor_by_id(self, actor_id: int, turn_num: int | None = None) -> str:
        """Return an actor's status as a line of text, made from get_status_actor_by_id.

        Arguments:
            actor_id (int): actor ID
            turn_num (int, optional): turn number, None for the current turn

        Returns:
            string: a string with actor's status
        """
        status = self.get_status_actor_by_id(actor_id, turn_num)
        if status is None:
            return ''

        slist = []
        s = self.get_text_strings_by_code('statusName').format(name=status['name'])
        if status['has_surrendered']:
            s += self.get_text_strings_by_code('statusSurrendered')
        elif not status['is_alive']:
            s += self.get_text_strings_by_code('statusDead')
        slist.append(s)
        slist.append(self.get_text_strings_by_code('statusHP').format(damage=status['hp']))

        if status['controller_id'] is not None:
            controller_name = self.get_name_by_id(status['controller_id'])
            slist.append(self.get_text_strings_by_code('statusController').format(name=controller_name))
        if status['attack_id'] is not None:
            attack_target_name = self.get_name_by_id(status['attack_id'])
            slist.append(self.get_text_strings_by_code('statusAttacking').format(attackname=attack_target_name))

        for code, turns_left in status['effects'].items():
            if turns_left == self.DATA_PERMANENT_DURATION:
                length = self.get_text_strings_by_code('statusPermanent')
            else:
                length = str(turns_left)
            s = self.get_text_strings_by_code('statusEffectLength')
            slist.append(s.format(spellname=self.get_effect_name(code), damage=length))

        if status['delayed_spell_id'] is not None:
            spell_name = self.spell_names[status['delayed_spell_id']]
            slist.append(self.get_text_strings_by_code('statusStored').format(spellname=spell_name))

        return ', '.join(slist)

    def get_name_by_id(self, actor_id: int, search_hands: bool = False) -> str:
        """Return a string with actor's name for correct actor IDs.

        Arguments:
            actor_id (int): actor ID, can be participant_id or monster_id.
            search_hands (bool): flag to include hand IDs and banked summon IDs to search.

        Returns:
            string: actor's name or 'nobody' in appropriate locale
        """
        name = ''
        target: DefaultParticipant | DefaultMonster | None = None
        search_alive_only = False
        if actor_id in self.get_ids_participants(search_alive_only):
            target = self.get_participant_by_id(actor_id, search_alive_only)
            if target is None:
                return ''
            name = target.name
        elif search_hands and actor_id in self.get_ids_hands(search_alive_only):
            target = self.get_participant_by_id(actor_id // self.DATA_HAND_ID_OFFSET)
            if target is None:
                return ''
            # A hand ID is its owner's ID x DATA_HAND_ID_OFFSET + the hand type (see set_hands_ids)
            if actor_id % self.DATA_HAND_ID_OFFSET == Actor.PLAYER_LEFT_HAND_ID:
                name = target.name + ' ' + self.get_text_strings_by_code('nameLH')
            elif actor_id % self.DATA_HAND_ID_OFFSET == Actor.PLAYER_RIGHT_HAND_ID:
                name = target.name + ' ' + self.get_text_strings_by_code('nameRH')
        # Delay Effect: the monster a participant's banked summon makes on the turn it is fired
        elif search_hands and actor_id in self.get_ids_banked_summons(search_alive_only):
            target = self.get_participant_by_id(actor_id // self.DATA_HAND_ID_OFFSET)
            if target is None:
                return ''
            name = target.name + ' ' + self.get_text_strings_by_code('nameBankedSummon')
        elif actor_id in self.get_ids_monsters(search_alive_only):
            target = self.get_monster_by_id(actor_id, search_alive_only)
            if target is None:
                return ''
            name_code = -1
            name_multiplier = 0
            if target.monster_type in [self.MONSTER_TYPE_FIREELEM, self.MONSTER_TYPE_ICEELEM]:
                name_code = 0
                name_multiplier = 0
            elif target.monster_type in [
                self.MONSTER_TYPE_GOBLIN,
                self.MONSTER_TYPE_OGRE,
                self.MONSTER_TYPE_TROLL,
                self.MONSTER_TYPE_GIANT,
            ]:
                count = 0
                for m in self.monster_list:
                    if m.id == target.id:
                        break
                    if m.monster_type == target.monster_type:
                        count += 1
                size = len(self.monster_name_codes[target.monster_type])
                name_code = count % size
                name_multiplier = count // size
            if name_code == -1:
                name = self.get_text_strings_by_code('nameNobody')
            else:
                name = (
                    (self.get_text_strings_by_code('nameMonsterExtra') + ' ') * name_multiplier
                    + self.monster_names[target.monster_type][name_code]
                    + ' '
                    + self.monster_classes[target.monster_type]
                )
        else:
            name = self.get_text_strings_by_code('nameNobody')

        return name

    def get_gesture_log_entry(self, gesture_lh: str, gesture_rh: str) -> tuple[str, str]:
        """Get codes for localized strings for LH and RH gestures to use in log.

        Arguments:
            gesture_lh (str): gesture for left hand
            gesture_rh (str): gesture for right hand

        Returns:
            tuple: codes of localization text strings associated with gestures
        """
        code_lh = ''
        code_rh = ''

        if gesture_lh == 'C' and gesture_rh == 'C':
            code_lh = 'gestureC'
            return (code_lh, code_rh)

        match gesture_lh:
            case '-':
                code_lh = 'gestureN'
            case 'C':
                code_lh = 'gestureC2'
            case 'D':
                code_lh = 'gestureD'
            case 'F':
                code_lh = 'gestureF'
            case 'P':
                code_lh = 'gestureP'
            case 'S':
                code_lh = 'gestureS'
            case 'W':
                code_lh = 'gestureW'
            case '>':
                code_lh = 'gestureT'
            case _:
                code_lh = 'gestureN'

        match gesture_rh:
            case '-':
                code_rh = 'gestureN'
            case 'C':
                code_rh = 'gestureC2'
            case 'D':
                code_rh = 'gestureD'
            case 'F':
                code_rh = 'gestureF'
            case 'P':
                code_rh = 'gestureP'
            case 'S':
                code_rh = 'gestureS'
            case 'W':
                code_rh = 'gestureW'
            case '>':
                code_rh = 'gestureT'
            case _:
                code_rh = 'gestureN'

        return (code_lh, code_rh)

    def get_turn_type(self, turn_num: int) -> int:
        """Get current turn type.

        Arguments:
            turn_num (int): turn number

        Returns:
            turn_type (int): type of the turn (1: normal, 2: hasted, 3: timestopped)
        """
        return self.turns_info[turn_num]['turn_type']

    def get_ids_participants_hasted(self) -> list[int]:
        """Get list of participants that are affected by Haste this turn.

        Returns:
            list: integer IDs of participants
        """
        plist = []
        for participant_id in self.get_ids_participants():
            p = self.get_participant_by_id(participant_id)
            if p is None:
                continue
            if p.affected_by_haste(self.current_turn):
                plist.append(participant_id)
        return plist

    def get_ids_participants_timestopped(self) -> list[int]:
        """Get list of participants that are affected by Timestop this turn.

        Returns:
            list: integer IDs of participants
        """
        plist = []
        for participant_id in self.get_ids_participants():
            p = self.get_participant_by_id(participant_id)
            if p is None:
                continue
            if p.affected_by_timestop(self.current_turn):
                plist.append(participant_id)
        return plist

    def get_participant_turn_active_status(self, participant_id: int) -> bool:
        """Check if participant is active (can submit orders) this turn.

        Arguments:
            participant_id (int): participant ID

        Returns:
            bool: active flag
        """
        if self.get_match_status_finished():
            return False

        p = self.get_participant_by_id(participant_id)
        if p is None:
            return False
        if self.is_current_turn_timestopped():
            return p.is_alive and p.affected_by_timestop(self.current_turn)
        elif self.is_current_turn_hasted():
            return p.is_alive and p.affected_by_haste(self.current_turn)
        else:
            return p.is_alive

    def get_ids_participants_active(self) -> list[int]:
        """Get list of participants that are active this turn.

        Returns:
            list: integer IDs of participants
        """
        if self.is_current_turn_timestopped():
            return self.get_ids_participants_timestopped()
        if self.is_current_turn_hasted():
            return self.get_ids_participants_hasted()
        return self.get_ids_participants()

    def is_current_turn_normal(self) -> bool:
        """Check if the current turn is normal (not hasted and not timestopped).

        Returns:
            bool: True if turn is normal, False otherwise
        """
        return self.get_turn_type(self.current_turn) == self.TURN_TYPE_NORMAL

    def is_current_turn_hasted(self) -> bool:
        """Check if the current turn is Hasted.

        Returns:
            bool: True if turn is Hasted, False otherwise
        """
        return self.get_turn_type(self.current_turn) == self.TURN_TYPE_HASTED

    def is_current_turn_timestopped(self) -> bool:
        """Check if the current turn is Timestopped.

        Returns:
            bool: True if turn is Timestopped, False otherwise
        """
        return self.get_turn_type(self.current_turn) == self.TURN_TYPE_TIMESTOPPED

    def check_gesture_visibility(self, turn_num: int, participant_id: int, pov_id: int) -> bool:
        """Check visibility between two participants.

        Arguments:
            turn_num (int): turn number
            participant_id (int): ID of the participant who made the gesture
            pov_id (int): ID of participant to output for

        Returns:
            bool: True for visible gesture, False otherwise
        """
        # Determine visibility
        print_flag = True
        # If we use global vision or if actor is pov
        if pov_id == -1 or participant_id == pov_id:
            print_flag = True
        # If we use common vision
        elif pov_id == 0:
            search_alive_only = False
            log_actor = self.get_participant_by_id(participant_id, search_alive_only)
            if log_actor is None:
                return False
            if log_actor.affected_by_invisibility(turn_num) or log_actor.affected_by_timestop(turn_num):
                print_flag = False
            else:
                print_flag = True
                for participant in self.participant_list:
                    if participant.affected_by_blindness(turn_num):
                        print_flag = False
                        break
        # If we use POV of specific participant
        else:
            # Check visibility between actors
            search_alive_only = False
            pov_actor = self.get_participant_by_id(pov_id, search_alive_only)
            log_actor = self.get_participant_by_id(participant_id, search_alive_only)
            if pov_actor is None or log_actor is None:
                return False
            if pov_actor.affected_by_timestop(turn_num):
                print_flag = True
            elif (
                pov_actor.affected_by_blindness(turn_num)
                or log_actor.affected_by_invisibility(turn_num)
                or log_actor.affected_by_timestop(turn_num)
            ):
                print_flag = False
            else:
                print_flag = True
        return print_flag

    def get_turn_last_played(self, participant_id: int, turn_num: int) -> int:
        """Return the last turn before turn_num in which this participant made gestures.

        Steps back only over extra turns (hasted or timestopped) that the participant sat out while alive.
        A missing normal turn, or a turn the participant started dead, ends the search.

        Arguments:
            participant_id (int): ID of the participant
            turn_num (int): the number of the turn to look back from

        Returns:
            int: turn number, or 0 if there is no such turn
        """
        p = self.get_participant_by_id(participant_id, False)
        if p is None:
            return 0
        t = turn_num - 1
        while t > 0:
            if t in self.match_gestures[participant_id]:
                return t
            if self.get_turn_type(t) == self.TURN_TYPE_NORMAL or not p.states[t - 1]['is_alive']:
                return 0
            t -= 1
        return 0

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
        g = ''
        # Before turn 1 is played, no participant has gestures yet
        if turn_num in self.match_gestures.get(participant_id, {}):
            print_flag = self.check_gesture_visibility(turn_num, participant_id, pov_id)
            # Output gestures respecting visibility
            if print_flag:
                participant = self.get_participant_by_id(participant_id, False)
                if participant is None:
                    return g
                if respect_antispell and participant.states[turn_num]['antispelled']:
                    g = '-'
                else:
                    g = self.get_gesture(participant_id, turn_num, hand)
            else:
                g = '?'
        elif respect_spaces:
            participant = self.get_participant_by_id(participant_id, False)
            if participant is None:
                return g
            if respect_antispell and participant.states[turn_num]['antispelled']:
                g = '-'
            else:
                g = ' '

        return g

    def get_gesture_last(
        self,
        participant_id: int,
        hand: int,
        respect_antispell: bool = True,
        respect_spaces: bool = False,
        pov_id: int = -1,
    ) -> str:
        """Return the last gesture for this participant and hand.

        Note that on some turns a participant might not have made any gestures,
        so we have to go through all gestures and check turn_num each time.

        Arguments:
            participant_id (int): ID of the participant who made the gesture
            hand (int): {1: left hand, 2: right hand}
            respect_antispell (bool, optional): flag to replace AntiSpelled gestures with '-'
            respect_spaces (bool, optional): flag for using spaces instead of missing gestures
            pov_id (int, optional): ID of participant to output for

        Returns:
            string: gesture str(1) that was shown by this participant with this hand if any, empty string otherwise
        """
        turn_num = max(self.match_gestures[participant_id])
        g = self.get_gesture_filtered(participant_id, turn_num, hand, respect_antispell, respect_spaces, pov_id)
        return g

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
        g = ''
        respect_antispell = True
        if participant_id in self.match_gestures:
            for turn_num in range(1, self.current_turn + 1):
                g += self.get_gesture_filtered(
                    participant_id, turn_num, hand, respect_antispell, respect_spaces, pov_id
                )
        return g

    def get_gesture_history_reversed_for_matching(
        self, participant_id: int, hand: int, max_spell_length: int, pov_id: int = -1
    ) -> str:
        """Return the last gestures shown by this participant with this hand, the latest first.

        Goes back from the current turn until it has enough gestures for the longest spell, or to the first turn
        on which the participant was antispelled or dead. A turn without gestures (another participant's hasted or
        time-stopped turn) is skipped and doesn't count towards max_spell_length.

        Arguments:
            participant_id (int): ID of the participant who made the gesture
            hand (int): {1: left hand, 2: right hand}
            max_spell_length (int): max spell length defined by the spellbook
            pov_id (int, optional): ID of participant to output for

        Returns:
            string: up to max_spell_length gestures, the latest first; empty string if there are none
        """
        g = ''
        respect_antispell = False
        respect_spaces = False
        if participant_id in self.match_gestures:
            participant = self.get_participant_by_id(participant_id)
            if participant is None:
                return g
            for turn_num in range(self.current_turn, 0, -1):
                if (
                    len(g) == max_spell_length
                    or turn_num not in participant.states
                    or not participant.states[turn_num]['is_alive']
                    or participant.states[turn_num]['antispelled']
                ):
                    break
                g += self.get_gesture_filtered(
                    participant_id, turn_num, hand, respect_antispell, respect_spaces, pov_id
                )
        return g

    # TURN LOGIC functions

    def set_next_turn_type(self) -> None:
        """Set the type of the next turn."""
        self.turns_info[self.current_turn + 1] = self.get_turn_info_template()

        next_turn_type = self.TURN_TYPE_NORMAL
        next_turn_haste_counter = 0
        next_turn_timestop_counter = 0
        # Count all participants that are hasted or timestopped during the next turn
        for p in self.participant_list:
            if p.is_alive:
                if p.effects[self.current_turn + 1]['TimeStop'] > 0:
                    next_turn_timestop_counter += 1
                if self.is_current_turn_normal() and (
                    p.effects[self.current_turn]['Haste'] > 0 or p.effects[self.current_turn + 1]['Haste'] > 0
                ):
                    next_turn_haste_counter += 1
        # Timestop has priority over haste
        if next_turn_timestop_counter:
            next_turn_type = self.TURN_TYPE_TIMESTOPPED
        elif next_turn_haste_counter:
            next_turn_type = self.TURN_TYPE_HASTED
        self.turns_info[self.current_turn + 1]['turn_type'] = next_turn_type

    def check_sickness_effects(self) -> None:
        """Check participants affected by Disease or Poison.

        Those who reached effect value 1, die at the end of a turn that is followed by a normal turn.
        This means the engine needs to know the next turn type, so set_next_turn_type() needs to run before this.
        """
        if self.get_turn_type(self.current_turn + 1) != self.TURN_TYPE_NORMAL:
            return
        for p in self.participant_list:
            if p.is_alive:
                if p.effects[self.current_turn]['Disease'] == 1:
                    self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'effectDiseaseFatal', actor_id=p.id)
                    p.destroy_eot = True
                if p.effects[self.current_turn]['Poison'] == 1:
                    self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'effectPoisonFatal', actor_id=p.id)
                    p.destroy_eot = True

    def may_commit_suicide(self, participant_id: int) -> bool:
        """Return whether a suicide order from the participant counts this turn, as of the turn's state so far.

        Suicide rule: a wizard under a permanent Paralysis, Amnesia, Charm Person or Confusion may kill themselves.
        Read when the turn opens, it tells a client whether to offer the order; the clean-up phase reads it again, so
        an effect removed during the turn (Dispel Magic) voids the order.

        Arguments:
            participant_id (int): participant ID

        Returns:
            bool: True if the order counts; False otherwise, and for a dead or unknown participant
        """
        p = self.get_participant_by_id(participant_id)
        if p is None:
            return False
        # Permanent Paralysis allows suicide
        if p.affected_by_paralysis_permanent(self.current_turn):
            return True
        # Permanent Amnesia allows suicide
        if p.affected_by_amnesia_permanent(self.current_turn):
            return True
        # Permanent Charm Person allows suicide
        if p.affected_by_charm_person_permanent(self.current_turn):
            return True
        # Permanent Confusion allows suicide
        if p.affected_by_confusion_permanent(self.current_turn):
            return True
        return False

    def kill_suicided_participants(self, match_orders: 'DefaultOrders') -> None:
        """Kill suicided participants.

        Set is_alive to False for participants that gave the suicide order and may commit suicide
        (see may_commit_suicide).

        Arguments:
            match_orders (object): DefaultOrders instance, orders for this turn
        """
        for participant_id in self.get_ids_participants():
            order = match_orders.search_orders(self.match_id, self.current_turn, participant_id)
            if order is None:
                continue
            if order.commit_suicide and self.may_commit_suicide(participant_id):
                p = self.require_participant(participant_id)
                p.is_alive = False
                p.turn_destroyed = self.current_turn
                self.add_log_entry(self.LOG_ACTOR_DEATH, 'resultActorSuicides', actor_id=p.id, pronoun_owner_id=p.id)

    def kill_surrendered_participants(self) -> None:
        """Set is_alive to False for participants who showed P/P."""
        respect_antispell = False
        for p in self.participant_list:
            if (
                p.is_alive
                and self.get_gesture_filtered(p.id, self.current_turn, Actor.PLAYER_LEFT_HAND_ID, respect_antispell)
                == 'P'
                and self.get_gesture_filtered(p.id, self.current_turn, Actor.PLAYER_RIGHT_HAND_ID, respect_antispell)
                == 'P'
            ):
                p.is_alive = False
                p.turn_destroyed = self.current_turn
                p.turn_surrendered = self.current_turn

    def resolve_surrenders_eot(self) -> None:
        """Log this turn's surrenders, or void them if every other remaining wizard died."""
        surrendered_now = [p for p in self.participant_list if p.turn_surrendered == self.current_turn]
        surrendered_teams = {p.team_id for p in surrendered_now}
        # Rule: nobody is left alive and the surrenderers are one team - the surrender is void
        if not self.get_ids_participants() and len(surrendered_teams) == 1:
            for p in surrendered_now:
                p.is_alive = True
                p.turn_destroyed = -1
                p.turn_surrendered = -1
        else:
            for p in surrendered_now:
                self.add_log_entry(self.LOG_ACTOR_DEATH, 'resultActorSurrenders', actor_id=p.id)

    def revive_risen_participants(self) -> None:
        """Set is_alive to True and do other revival procedures for participants that were affected with Raise Dead."""
        for p in self.participant_list:
            # Only a participant who was dead when Raise Dead was cast is revived:
            # Raise Dead at a live participant only heals (resolve_spell_raise_dead), and does not save them from dying
            # this turn
            if p.states[self.current_turn]['risenfromdead'] and not p.states[self.current_turn]['is_alive']:
                self.add_log_entry(
                    self.LOG_COUNTERS_AND_DEFLECTS,
                    'castRaiseDeadActorRisen',
                    actor_id=p.states[self.current_turn]['risenfromdead'],
                    target_id=p.id,
                )
                p.is_alive = True
                p.turn_destroyed = -1
                p.destroy_eot = False
                p.hp = p.starting_hp
                p.init_effects_and_states(self.current_turn)
                p.init_effects_and_states(self.current_turn + 1)

    def update_effects_on_monsters_eot(self) -> None:
        """EOT tick down all effects on monsters.

        Monsters attack only on normal turns; hasted and timestopped turns extend the normal turn before them.
        PShield, MShield and Magic Mirror tick as on participants. All other effects, mind spells included, tick down
        once per normal turn and its extra turns (on participants, mind spells tick only at the end of a normal turn).
        """
        for m in self.monster_list:
            for s in m.effects[self.current_turn]:
                # The turn keeps its own values; only the next turn gets the ticked-down ones
                decrease_this_effect = 0
                if m.is_alive:
                    if s in ['PShield', 'MShield']:
                        # PShield and MShield always expire in 1 turn, unless next turn is hasted
                        if self.get_turn_type(self.current_turn + 1) in [
                            self.TURN_TYPE_NORMAL,
                            self.TURN_TYPE_TIMESTOPPED,
                        ]:
                            decrease_this_effect = 1
                    elif s == 'MagicMirror':
                        # Magic Mirror ends with its turn, even when the next turn is hasted
                        decrease_this_effect = 1
                    elif self.get_turn_type(self.current_turn + 1) == self.TURN_TYPE_NORMAL:
                        # Hasted and timestopped turns extend the normal turn before them, so other effects
                        # tick down only when the next turn is normal (once per normal turn and its extra turns).
                        # Mind spells too: monsters attack only on normal turns, so a one-turn effect cast at a
                        # monster during an extra turn (Paralysis, Time Stop) ends before its next attack and does
                        # nothing
                        decrease_this_effect = 1
                if m.effects[self.current_turn][s] in [0, self.DATA_PERMANENT_DURATION]:
                    # Nothing to tick down, or permanent
                    decrease_this_effect = 0

                # Pass remaining effects to the next turn
                if m.effects[self.current_turn][s] - decrease_this_effect > m.effects[self.current_turn + 1][s]:
                    m.effects[self.current_turn + 1][s] = m.effects[self.current_turn][s] - decrease_this_effect
            # Store hp and is_alive
            m.states[self.current_turn]['hp'] = m.hp
            m.states[self.current_turn]['is_alive'] = m.is_alive
            # Store controlled id and attack target id
            m.states[self.current_turn]['controller_id'] = m.controller_id
            m.states[self.current_turn]['attack_id'] = m.attack_id

    def update_effects_on_participants_eot(self) -> None:
        """EOT tick down all effects on participants.

        Skipped for turns that are followed by hasted or timestopped turns.
        """
        for p in self.participant_list:
            if p.is_alive:
                # Blindness and Invisibility take hold starting from the next (normal) turn and last 3 full turns with
                # extras
                # ("for the next 3 turns not including the one in which the spell was cast"; hasted and timestopped
                # turns extend the normal turn before them). A value that lands on an extra turn is held (in states)
                # until the next turn is normal.
                held = max(p.states[self.current_turn]['blindness_held'], p.effects[self.current_turn + 1]['Blindness'])
                if self.get_turn_type(self.current_turn + 1) == self.TURN_TYPE_NORMAL:
                    # The next turn is normal: the held value takes effect on it
                    p.effects[self.current_turn + 1]['Blindness'] = held
                else:
                    # The next turn is hasted or timestopped: keep holding the value through it
                    p.states[self.current_turn + 1]['blindness_held'] = held
                    p.effects[self.current_turn + 1]['Blindness'] = 0
                held = max(
                    p.states[self.current_turn]['invisibility_held'], p.effects[self.current_turn + 1]['Invisibility']
                )
                if self.get_turn_type(self.current_turn + 1) == self.TURN_TYPE_NORMAL:
                    # The next turn is normal: the held value takes effect on it
                    p.effects[self.current_turn + 1]['Invisibility'] = held
                else:
                    # The next turn is hasted or timestopped: keep holding the value through it
                    p.states[self.current_turn + 1]['invisibility_held'] = held
                    p.effects[self.current_turn + 1]['Invisibility'] = 0

                if self.get_turn_type(self.current_turn + 1) == self.TURN_TYPE_NORMAL:
                    # Log the end of Blindness & Invisibility
                    if p.effects[self.current_turn]['Blindness'] == 1:
                        self.add_log_entry(self.LOG_MINDSPELLS, 'effectBlindness2', actor_id=p.id)
                    if p.effects[self.current_turn]['Invisibility'] == 1:
                        self.add_log_entry(self.LOG_MINDSPELLS, 'effectInvisibility2', actor_id=p.id)

                    # Log the start of Blindness & Invisibility
                    if p.effects[self.current_turn + 1]['Blindness'] in [3, self.DATA_PERMANENT_DURATION]:
                        self.add_log_entry(self.LOG_MINDSPELLS, 'effectBlindness1', actor_id=p.id)
                    if p.effects[self.current_turn + 1]['Invisibility'] in [3, self.DATA_PERMANENT_DURATION]:
                        self.add_log_entry(self.LOG_MINDSPELLS, 'effectInvisibility1', actor_id=p.id)

                for s in p.effects[self.current_turn]:
                    decrease_this_effect = 0
                    if s in ['PShield', 'MShield']:
                        # PShield and MShield always expire in 1 turn, unless next turn is hasted
                        if self.get_turn_type(self.current_turn + 1) in [
                            self.TURN_TYPE_NORMAL,
                            self.TURN_TYPE_TIMESTOPPED,
                        ]:
                            decrease_this_effect = 1
                    elif s == 'MagicMirror':
                        # Magic Mirror ends with its turn, even when the next turn is hasted
                        decrease_this_effect = 1
                    elif s in self.mindspell_effects:
                        # MindSpell effects tick down if current turn is normal
                        if (
                            self.is_current_turn_normal()
                            and p.effects[self.current_turn][s] < self.DATA_PERMANENT_DURATION
                        ):
                            decrease_this_effect = 1
                    else:
                        # All other effects tick down if the next turn is normal
                        if (
                            self.get_turn_type(self.current_turn + 1) == self.TURN_TYPE_NORMAL
                            and p.effects[self.current_turn][s] < self.DATA_PERMANENT_DURATION
                        ):
                            decrease_this_effect = 1

                    # If there are effects remaining this turn, pass them to the next turn
                    if p.effects[self.current_turn][s] - decrease_this_effect > p.effects[self.current_turn + 1][s]:
                        p.effects[self.current_turn + 1][s] = p.effects[self.current_turn][s] - decrease_this_effect

                # If participant is permanently paralyzed, pass info about current para to the next turn
                if p.affected_by_paralysis_permanent(self.current_turn):
                    p.states[self.current_turn + 1]['paralyzed_by_id'] = p.states[self.current_turn]['paralyzed_by_id']
                    p.states[self.current_turn + 1]['paralyzed_hand_id'] = p.states[self.current_turn][
                        'paralyzed_hand_id'
                    ]

                # If participant is permanently charmed, pass info about current charm to the next turn
                if p.affected_by_charm_person_permanent(self.current_turn):
                    p.states[self.current_turn + 1]['charmed_by_id'] = p.states[self.current_turn]['charmed_by_id']

                # On a hasted or timestopped turn, a Paralysis / Charm Person that could not act this turn
                # (time stopped, or victim or caster not active) waits for the next turn
                if not self.is_current_turn_normal():
                    active_ids = self.get_ids_participants_active()
                    for state_key in ('paralyzed_by_id', 'charmed_by_id'):
                        caster_id = p.states[self.current_turn][state_key]
                        if caster_id and (
                            self.is_current_turn_timestopped() or p.id not in active_ids or caster_id not in active_ids
                        ):
                            p.states[self.current_turn + 1][state_key] = caster_id

                # If next turn is hasted or timestopped
                if self.get_turn_type(self.current_turn + 1) in [self.TURN_TYPE_HASTED, self.TURN_TYPE_TIMESTOPPED]:
                    # preserve mindspell counter to allow clashes
                    p.states[self.current_turn + 1]['mindspells_this_turn'] = p.states[self.current_turn][
                        'mindspells_this_turn'
                    ]
                # Pass delayed spell, if any, and CoL counter to the next turn
                if p.get_delayed_spell(self.current_turn) is not None:
                    p.set_delayed_spell(self.current_turn + 1, p.get_delayed_spell(self.current_turn))
                p.states[self.current_turn + 1]['clap_of_lightning'] = p.states[self.current_turn]['clap_of_lightning']

            # Update hp and is_alive for current turn - it could have changed during the turn
            p.states[self.current_turn]['hp'] = p.hp
            p.states[self.current_turn]['is_alive'] = p.is_alive
            # Save hp and is_alive as init values for next turn start (used by web version)
            p.states[self.current_turn + 1]['hp'] = p.hp
            p.states[self.current_turn + 1]['is_alive'] = p.is_alive

    def check_mindspells_preattack(
        self, a: DefaultMonster
    ) -> tuple[bool, bool, DefaultParticipant | DefaultMonster | None]:
        """Check mindspells pre-attack.

        Arguments:
            a (object): DefaultMonster instance, attacker
        """
        attack_flag = True
        replace_flag = False
        d: DefaultParticipant | DefaultMonster | None = None
        # Called once per monster per attack phase, before any attack (an elemental's included).
        # A monster cannot carry two mindspells at once: mindspells at the same target clash.
        # Elementals ignore Paralysis, Amnesia and Confusion and attack everyone as usual.
        # The spells still land and clash; Fear has no effect on any monster (below).
        # Bartle: elementals are unaffected by Paralysis
        if a.attack_all and a.affected_by_paralysis(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectMindSpellElemental', actor_id=a.id)
        # An elemental attacked everyone last turn, so Amnesia makes it attack everyone again
        elif a.attack_all and a.affected_by_amnesia(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectMindSpellElemental', actor_id=a.id)
        # Elementals are not confused either: they do not pick a random target
        elif a.attack_all and a.affected_by_confusion(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectMindSpellElemental', actor_id=a.id)
        # Paralysis: the monster does not attack
        elif a.affected_by_paralysis(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectParalysis2', actor_id=a.id)
            attack_flag = False
        # Under Bartle's rules, Amnesia does not prevent monsters from attacking, instead they attack prev target
        elif a.affected_by_amnesia(self.current_turn):
            if self.current_turn - 1 in a.states:
                a.states[self.current_turn]['attack_id'] = a.states[self.current_turn - 1]['attack_id']
                d = self.get_actor_by_id(a.states[self.current_turn - 1]['attack_id'])
            else:
                a.states[self.current_turn]['attack_id'] = 0
                d = None
            replace_flag = True
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectAmnesia2', actor_id=a.id, pronoun_owner_id=a.id)
        # Under Bartle's rules, Fear does not prevent monsters from attacking, so we just log it and pass
        elif a.affected_by_fear(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectFear3', actor_id=a.id)
        # Under Bartle's rules, Confused monsters attack random targets
        # However, permanent Confusion should inherit targets from previous turn
        elif (
            a.affected_by_confusion_permanent(self.current_turn)
            and a.turn_created <= self.current_turn - 1
            and a.affected_by_confusion_permanent(self.current_turn - 1)
        ):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectConfusion4', actor_id=a.id)
            defender_id = a.states[self.current_turn - 1]['attack_id']
            replace_flag = True
            d = self.get_actor_by_id(defender_id)
        elif a.affected_by_confusion(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectConfusion3', actor_id=a.id)
            defender_id = self.get_random_actor_id(a.id)
            replace_flag = True
            d = self.get_actor_by_id(defender_id)
        return (attack_flag, replace_flag, d)

    def attack_action(
        self,
        a: DefaultParticipant | DefaultMonster,
        d: DefaultParticipant | DefaultMonster | None,
        check_visibility: bool = True,
        check_shields: bool = True,
    ) -> None:
        """Resolve a single attack action.

        Arguments:
            a (object): DefaultParticipant or DefaultMonster instance, attacker
            d (object): DefaultParticipant or DefaultMonster instance or None, defender
            check_visibility (bool, optional): flag to check visibility (Blindness, Invis)
            check_shields (bool, optional): flag to check shields (PShield, Protection, Resists)
        """
        if d is None:
            self.add_log_entry(self.LOG_COUNTERS_AND_DEFLECTS, 'attackMissesNobody', actor_id=a.id)
            return

        # If we check visibility, we check visibility between attacker and defender
        if check_visibility and a.affected_by_blindness(self.current_turn):
            self.add_log_entry(self.LOG_COUNTERS_AND_DEFLECTS, 'attackMissesBlindness', actor_id=a.id, attack_id=d.id)
            return
        if check_visibility and d.affected_by_invisibility(self.current_turn):
            self.add_log_entry(
                self.LOG_COUNTERS_AND_DEFLECTS, 'attackMissesInvisibility', actor_id=a.id, attack_id=d.id
            )
            return

        # If we got here, we can actually attack.
        # a = Fire elem
        if a.damage_type == a.DAMAGE_TYPE_FIRE:
            if check_shields and d.affected_by_resist_heat_permanent(self.current_turn):
                self.add_log_entry(self.LOG_SHIELDS, 'effectResistHeat', actor_id=a.id, attack_id=d.id)
            elif check_shields and d.affected_by_pshield(self.current_turn):
                self.add_log_entry(
                    self.LOG_COUNTERS_AND_DEFLECTS, 'effectShieldFromElemental', actor_id=a.id, attack_id=d.id
                )
            else:
                d.decrease_hp(a.attack_damage)
                self.add_log_entry(
                    self.LOG_DAMAGE_AND_POISON,
                    'damagedByFireElem',
                    actor_id=a.id,
                    attack_id=d.id,
                    damage_amount=a.attack_damage,
                )
        # a = Ice elem
        elif a.damage_type == a.DAMAGE_TYPE_ICE:
            if check_shields and d.affected_by_resist_cold_permanent(self.current_turn):
                self.add_log_entry(self.LOG_SHIELDS, 'effectResistCold', actor_id=a.id, attack_id=d.id)
            elif check_shields and d.affected_by_pshield(self.current_turn):
                self.add_log_entry(
                    self.LOG_COUNTERS_AND_DEFLECTS, 'effectShieldFromElemental', actor_id=a.id, attack_id=d.id
                )
            else:
                d.decrease_hp(a.attack_damage)
                self.add_log_entry(
                    self.LOG_DAMAGE_AND_POISON,
                    'damagedByIceElem',
                    actor_id=a.id,
                    attack_id=d.id,
                    damage_amount=a.attack_damage,
                )
        # a = monster or stabbing participant
        elif a.damage_type == a.DAMAGE_TYPE_PHYSICAL:
            # if a is a timestopped (check_shields = False) monster, then it deals damage anyways
            # if a is a timestopped (check_shields = False) participant,
            #   then we check d.affected_by_pshield(1, 0) - shield, but not protection
            # if a is a regular participant (check_shields = True), then we check
            #   d.affected_by_pshield(1, 1) or simply d.affected_by_pshield()
            if (
                (not check_shields and a.type == Actor.ACTOR_TYPE_MONSTER)
                or (
                    not check_shields
                    and a.type == Actor.ACTOR_TYPE_PLAYER
                    and not d.affected_by_pshield(self.current_turn, True, False)
                )
                or (check_shields and not d.affected_by_pshield(self.current_turn))
            ):
                d.decrease_hp(a.attack_damage)
                self.add_log_entry(
                    self.LOG_DAMAGE_AND_POISON,
                    'damagedByMonster',
                    actor_id=a.id,
                    attack_id=d.id,
                    damage_amount=a.attack_damage,
                )
            else:
                self.add_log_entry(
                    self.LOG_COUNTERS_AND_DEFLECTS, 'effectShieldFromMonster', actor_id=a.id, attack_id=d.id
                )

    def check_stabs(self, match_orders: 'DefaultOrders') -> None:
        """Check for stab orders and resolve them.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
        """
        for p in self.participant_list:
            if p.is_alive:
                respect_antispell = False
                gesture_lh = self.get_gesture_filtered(p.id, self.current_turn, 1, respect_antispell)
                gesture_rh = self.get_gesture_filtered(p.id, self.current_turn, 2, respect_antispell)
                player_orders = match_orders.search_orders(self.match_id, self.current_turn, p.id)
                if player_orders is None:
                    continue
                # Get current turn gestures for all participants
                attack_id = 0
                stab_hand = False
                # If RH or LH tried to stab, use that as an order.
                # If both stabbed, Lh is ignored, consider that dagger is in RH.
                if gesture_rh == '>':
                    attack_id = player_orders.order_target_rh
                    stab_hand = True
                elif gesture_lh == '>':
                    attack_id = player_orders.order_target_lh
                    stab_hand = True
                else:
                    continue
                # Check if there was a target order. If not, get random opponent ID.
                target = None
                if attack_id == -1:
                    attack_id = self.get_random_opponent_id(p.id)
                # Get target object
                if attack_id > 0:
                    target = self.get_actor_by_id(attack_id)
                    if target is None:
                        attack_id = 0
                # Adjust shield and visibility checks based on turn type.
                if stab_hand:
                    if self.is_current_turn_timestopped():
                        check_visibility = False
                        check_shields = False
                    else:
                        check_visibility = True
                        check_shields = True
                    # Also ignore visibility in case of a self-stab
                    if attack_id == p.id:
                        check_visibility = False
                    # Commence stab
                    if attack_id > 0:
                        if not self.STAB_SELF_ALLOWED and attack_id == p.id:
                            self.add_log_entry(
                                self.LOG_COUNTERS_AND_DEFLECTS, 'stabSelf', actor_id=p.id, pronoun_owner_id=p.id
                            )
                        elif target is not None:
                            self.attack_action(p, target, check_visibility, check_shields)
                    else:
                        self.add_log_entry(self.LOG_COUNTERS_AND_DEFLECTS, 'stabMissesNobody', actor_id=p.id)

    def attack_phase(self, phase_type: int) -> None:
        """Process attack phase of a normal turn (and skip phase for hasted and timestopped turns).

        Note the difference:
        On timestopped or hasted turns (turns with hasted or timestopped participants)
        there is no attack phase at all.
        But on normal turns there can be up to 3 attack phases, first for normal monsters,
        second for hasted monsters and third for timestopped monsters.

        Arguments:
            phase_type (int): monsters that attack: TURN_TYPE_NORMAL, TURN_TYPE_HASTED or TURN_TYPE_TIMESTOPPED
        """
        # Skip attack phase entirely if turn is for timestopped or hasted participants
        # Note that a monster summoned during timestopped turn would not attack as well.
        if not self.is_current_turn_normal():
            return

        # For all monsters alive and of effect appropriate to phase_type
        for m in self.monster_list:
            if m.is_alive and (
                phase_type == self.TURN_TYPE_NORMAL
                or (phase_type == self.TURN_TYPE_HASTED and m.affected_by_haste(self.current_turn))
                or (phase_type == self.TURN_TYPE_TIMESTOPPED and m.affected_by_timestop(self.current_turn))
            ):
                # If monsters attacks everyone
                if m.attack_all:
                    check_shields = True
                    check_visibility = False
                    if phase_type == self.TURN_TYPE_NORMAL:
                        if m.monster_type == self.MONSTER_TYPE_FIREELEM:
                            self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackFireElem', actor_id=m.id)
                        elif m.monster_type == self.MONSTER_TYPE_ICEELEM:
                            self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackIceElem', actor_id=m.id)
                        check_shields = True
                    elif phase_type == self.TURN_TYPE_HASTED:
                        if m.monster_type == self.MONSTER_TYPE_FIREELEM:
                            self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackFireElemHasted', actor_id=m.id)
                        elif m.monster_type == self.MONSTER_TYPE_ICEELEM:
                            self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackIceElemHasted', actor_id=m.id)
                        check_shields = True
                    elif phase_type == self.TURN_TYPE_TIMESTOPPED:
                        if m.monster_type == self.MONSTER_TYPE_FIREELEM:
                            self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackFireElemTimestopped', actor_id=m.id)
                        elif m.monster_type == self.MONSTER_TYPE_ICEELEM:
                            self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackIceElemTimestopped', actor_id=m.id)
                        check_shields = False
                    attack_flag, replace_flag, d = self.check_mindspells_preattack(m)
                    if not attack_flag:
                        pass
                    else:
                        # Try to attack all participants
                        for p in self.participant_list:
                            if p.is_alive:
                                self.attack_action(m, p, check_visibility, check_shields)
                        # Try to attack all monsters (except self)
                        for mm in self.monster_list:
                            if mm.is_alive and m.id != mm.id:
                                self.attack_action(m, mm, check_visibility, check_shields)
                # If monster attacks one target
                else:
                    # Get target
                    if m.attack_id > 0:
                        target = self.get_actor_by_id(m.attack_id)
                        if target is None:
                            m.attack_id = 0
                    else:
                        target = None
                    # Determine if visibility and shields affect attacks in this phase
                    if phase_type == self.TURN_TYPE_NORMAL:
                        check_visibility = True
                        check_shields = True
                    elif phase_type == self.TURN_TYPE_HASTED:
                        self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackMonsterHasted', actor_id=m.id)
                        check_visibility = True
                        check_shields = True
                    elif phase_type == self.TURN_TYPE_TIMESTOPPED:
                        self.add_log_entry(self.LOG_DAMAGE_AND_POISON, 'attackMonsterTimestopped', actor_id=m.id)
                        check_visibility = False
                        check_shields = False
                    attack_flag, replace_flag, d = self.check_mindspells_preattack(m)
                    if attack_flag:
                        if not replace_flag:
                            d = target
                        self.attack_action(m, d, check_visibility, check_shields)

    def process_match_start(self) -> None:
        """Start the match.

        Initiate turn counter and log match start actions for all participants.
        """
        # Set match_status to 1 and current_turn to 0
        self.set_match_status_ongoing()
        self.set_current_turn(0)

        # log 'bows' for all participants
        for participant_id in self.get_ids_participants_active():
            self.add_log_entry(self.LOG_GESTURE, 'actorBows', actor_id=participant_id)

        # Finish turn 0 and update statuses for turn 1
        self.update_effects_on_participants_eot()

        # Set current_turn to 1
        self.set_current_turn(1)

    def process_match_turn(self, match_orders: 'DefaultOrders', match_spellbook: 'DefaultSpellBook') -> None:
        """Process match turn.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
            match_spellbook (object): DefaultSpellBook instance, match spellbook
        """
        # Turn startup
        self.process_turn_phase_startup()

        # Spellcasting
        self.process_turn_phase_cast(match_orders, match_spellbook)

        # Combat
        self.process_turn_phase_attack(match_orders)

        # Clean-up
        self.process_turn_phase_cleanup(match_orders)

    def process_turn_phase_startup(self) -> None:
        """Process turn phase 0 - initiation."""
        # Init EnS for the upcoming turn
        for p in self.participant_list:
            # Init storage for the next turn
            p.init_effects_and_states(self.current_turn + 1)

        for m in self.monster_list:
            # Init storage for the next turn
            m.init_effects_and_states(self.current_turn + 1)

    def process_turn_phase_cast(self, match_orders: 'DefaultOrders', match_spellbook: 'DefaultSpellBook') -> None:
        """Process turn phase 1 - spellcasting.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
            match_spellbook (object): DefaultSpellBook instance, match spellbook
        """
        # Step 1.0 - clear stack
        match_spellbook.clear_stack()

        # Step 1.1 - determine gestures for the turn
        match_spellbook.determine_gestures(match_orders, self)

        # Step 1.2 - log effects and gestures events for the turn
        match_spellbook.log_effects_bot(match_orders, self)
        match_spellbook.log_gesture_messages(self)

        # Step 1.3 - make a list of spells that match gestures for all participants
        match_spellbook.match_spell_pattern(self)

        # Step 1.4 - cast delayed spells, if any and if ordered, for all participants
        match_spellbook.check_delayed_spell_cast(match_orders, self)

        # Step 1.5 - select spells to cast (and their targets) for all participants
        match_spellbook.select_spells_for_stack(match_orders, self)

        # Step 1.6 - sort spell queue by priority
        match_spellbook.sort_spells_by_priority()

        # Step 1.7 - cast spells in queue
        match_spellbook.cast_spells(self)

        # Step 1.8 - pre-resolution checks (elem, Raise Dead vs Finger of Death, target of a spell banked this turn)
        match_spellbook.check_elemental_spells_clash(self)
        match_spellbook.check_raise_dead_finger_of_death_clash(self)
        match_spellbook.check_delayed_spell_target(self)

        # Step 1.9 - resolve spells
        match_spellbook.resolve_spells(self)

        # Step 1.10 - post-resolution checks (mindspells)
        match_spellbook.check_mindspells_clash(self)

    def process_turn_phase_attack(self, match_orders: 'DefaultOrders') -> None:
        """Process turn phase 2 - combat.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
        """
        # Step 2.1 - remove monsters killed by fast spells
        self.kill_monsters_before_attack()

        # Step 2.2 - determine attack targets
        self.give_attack_orders(match_orders)

        # Step 2.3 - regular monster attacks
        self.attack_phase(self.TURN_TYPE_NORMAL)

        # Step 2.4 - stabs
        self.check_stabs(match_orders)

        # Step 2.5 - hasted monster attacks
        self.attack_phase(self.TURN_TYPE_HASTED)

        # Step 2.6 - timestopped monster attacks
        self.attack_phase(self.TURN_TYPE_TIMESTOPPED)

    def process_turn_phase_cleanup(self, match_orders: 'DefaultOrders') -> None:
        """Process turn phase 3 - clean-up.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
        """
        # Step 3.1 - destroy monsters killed in combat or by slow spells
        self.kill_monsters_eot()

        # Step 3.2 - destroy players killed in combat or by spells
        self.kill_participants_eot()

        # Step 3.3 - destroy players that suicided (while being affected by a permanent mindspell)
        self.kill_suicided_participants(match_orders)

        # Step 3.4 - destroy players that surrendered
        self.kill_surrendered_participants()

        # Step 3.5 - revive players that were risen from dead
        self.revive_risen_participants()

        # Step 3.6 - update next turn type
        self.set_next_turn_type()

        # Step 3.7 - destroy players that died of sickness (only if the next turn is normal)
        self.check_sickness_effects()
        self.kill_participants_eot()

        # Step 3.8 - check for game over
        self.resolve_surrenders_eot()
        self.check_match_end_eot()

        # Step 3.9 - update effects on monsters and participants
        self.update_effects_on_monsters_eot()
        self.update_effects_on_participants_eot()
