from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from spellweavers.default.class_default_matchdata import DefaultMatchData
    from spellweavers.default.class_default_orders import DefaultOrders

from spellweavers.core.class_actor import Actor
from spellweavers.core.class_spellbook import Spell, SpellBook, SpellDefinition
from spellweavers.default.class_default_actor import DefaultMonster, DefaultParticipant


class DefaultSpellBook(SpellBook):
    """SpellBook class, Bartle's original spells and rules."""

    MAX_SPELL_LENGTH = 8

    # Under Bartle's rules spells can target the dead (Raise Dead)
    SPELL_TARGET_ALIVE_ONLY = False

    def __init__(self) -> None:
        """Init spellbook."""
        title = "Default"
        gesture_dict = {'C': '.', 'D': '.', 'F': '.', 'P': '.', 'S': '.', 'W': '.', '>': '.'}
        super().__init__(title, gesture_dict)

        self.spellbook_code = 'Default'

        self.gesture_dict_paralysis: dict[str, str | int | None] = {
            'C': 'F',
            'D': 'D',
            'F': 'F',
            'P': 'P',
            'S': 'D',
            'W': 'P',
            '>': '>',
        }
        self.gesture_dict_fear: dict[str, str | int | None] = {
            'C': 'W',
            'D': 'W',
            'F': 'W',
            'P': 'P',
            'S': 'W',
            'W': 'W',
            '>': '>',
        }

        self.spell_definitions: list[SpellDefinition] = self.get_spell_definitions()
        self.valid_spell_ids = [k['id'] for k in self.spell_definitions]

        default_flags = {'delayed': False}
        for spell_definition in self.spell_definitions:
            self.add_spell(spell_definition, flags=default_flags)

    @property
    def valid_gestures_feared(self) -> list[str]:
        """Gestures a participant under Fear can make: the outcomes of the Fear table, plus no gesture.

        Returns:
            list: valid gestures, in valid_gestures order
        """
        allowed = set(self.gesture_dict_fear.values()) | {'-'}
        return [g for g in self.valid_gestures if g in allowed]

    def get_spell_definitions(self) -> list[SpellDefinition]:
        """Called from __init__ before a subclass's own __init__ code runs, so an override must not depend
        on attributes the subclass sets after super().__init__().
        Return this spellbook's spell table (a fresh list on every call)."""
        # fmt: off
        return [
            {'id': 1, 'priority': 1, 'patterns': ["cDPW"], 'default_target': 'self', 'duration': 1,
                'code': 'dispel_magic', 'tags': []},
            {'id': 2, 'priority': 2, 'patterns': ["WPP", "WWS"], 'default_target': 'self', 'duration': 1,
                'code': 'counter_spell', 'tags': []},
            {'id': 3, 'priority': 3, 'patterns': ["cw"], 'default_target': 'self', 'duration': 1,
                'code': 'magic_mirror', 'tags': []},
            {'id': 41, 'priority': 4, 'patterns': ["DWWFWc"], 'default_target': 'nobody', 'duration': 1,
                'code': 'raise_dead', 'tags': []},
            {'id': 4, 'priority': 5, 'patterns': ["SFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_goblin', 'tags': ["summon", ]},
            {'id': 5, 'priority': 6, 'patterns': ["PSFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_ogre', 'tags': ["summon", ]},
            {'id': 6, 'priority': 7, 'patterns': ["FPSFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_troll', 'tags': ["summon", ]},
            {'id': 7, 'priority': 8, 'patterns': ["WFPSFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_giant', 'tags': ["summon", ]},
            {'id': 8, 'priority': 9, 'patterns': ["cSWWS"], 'default_target': 'nobody', 'duration': 1,
                'code': 'summon_fire_elemental', 'tags': ["summon", ]},
            {'id': 9, 'priority': 10, 'patterns': ["cSWWS"], 'default_target': 'nobody', 'duration': 1,
                'code': 'summon_ice_elemental', 'tags': ["summon", ]},
            {'id': 10, 'priority': 11, 'patterns': ["PWPWWc"], 'default_target': 'self', 'duration': 3,
                'code': 'haste', 'tags': ["permanentable", ]},
            {'id': 11, 'priority': 12, 'patterns': ["SPPc"], 'default_target': 'self', 'duration': 1,
                'code': 'time_stop', 'tags': []},
            {'id': 12, 'priority': 13, 'patterns': ["WWP"], 'default_target': 'self', 'duration': 3,
                'code': 'protection', 'tags': ["permanentable", ]},
            {'id': 13, 'priority': 14, 'patterns': ["WWFP"], 'default_target': 'self', 'duration': 9999,
                'code': 'resist_heat', 'tags': []},
            {'id': 14, 'priority': 15, 'patterns': ["SSFP"], 'default_target': 'self', 'duration': 9999,
                'code': 'resist_cold', 'tags': []},
            {'id': 15, 'priority': 16, 'patterns': ["FFF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'paralysis', 'tags': ["permanentable", "mindspell", ], 'effect': 'Paralysis'},
            {'id': 16, 'priority': 17, 'patterns': ["DPP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'amnesia', 'tags': ["permanentable", "mindspell", ], 'effect': 'Amnesia'},
            {'id': 17, 'priority': 18, 'patterns': ["SWD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'fear', 'tags': ["permanentable", "mindspell", ], 'effect': 'Fear'},
            {'id': 18, 'priority': 19, 'patterns': ["DSF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'confusion', 'tags': ["permanentable", "mindspell", ], 'effect': 'Confusion'},
            {'id': 19, 'priority': 20, 'patterns': ["PSDD"], 'default_target': 'self', 'duration': 1,
                'code': 'charm_monster', 'tags': ["mindspell", ]},
            {'id': 20, 'priority': 21, 'patterns': ["PSDF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'charm_person', 'tags': ["permanentable", "mindspell", ], 'effect': 'CharmPerson'},
            {'id': 21, 'priority': 22, 'patterns': ["DSFFFc"], 'default_target': 'opponent', 'duration': 6,
                'code': 'disease', 'tags': []},
            {'id': 22, 'priority': 23, 'patterns': ["DWWFWD"], 'default_target': 'opponent', 'duration': 6,
                'code': 'poison', 'tags': []},
            {'id': 23, 'priority': 24, 'patterns': ["DFW"], 'default_target': 'self', 'duration': 1,
                'code': 'cure_light_wounds', 'tags': []},
            {'id': 24, 'priority': 25, 'patterns': ["DFPW"], 'default_target': 'self', 'duration': 1,
                'code': 'cure_heavy_wounds', 'tags': []},
            {'id': 25, 'priority': 26, 'patterns': ["SPF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'antispell', 'tags': []},
            {'id': 26, 'priority': 27, 'patterns': ["DWFFd"], 'default_target': 'opponent', 'duration': 3,
                'code': 'blindness', 'tags': ["permanentable", ]},
            {'id': 27, 'priority': 28, 'patterns': ["PPws"], 'default_target': 'self', 'duration': 3,
                'code': 'invisibility', 'tags': ["permanentable", ]},
            {'id': 28, 'priority': 29, 'patterns': ["SPFPSDW"], 'default_target': 'self', 'duration': 3,
                'code': 'permanency', 'tags': ["permanentable", ]},
            {'id': 29, 'priority': 30, 'patterns': ["DWSSSP"], 'default_target': 'self', 'duration': 3,
                'code': 'delay_effect', 'tags': ["permanentable", ]},
            {'id': 30, 'priority': 31, 'patterns': ["PDWP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'remove_enchantment', 'tags': []},
            {'id': 31, 'priority': 32, 'patterns': ["P"], 'default_target': 'self', 'duration': 1,
                'code': 'shield', 'tags': []},
            {'id': 32, 'priority': 33, 'patterns': ["SD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'magic_missile', 'tags': []},
            {'id': 33, 'priority': 34, 'patterns': ["WFP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'cause_light_wounds', 'tags': []},
            {'id': 34, 'priority': 35, 'patterns': ["WPFD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'cause_heavy_wounds', 'tags': []},
            {'id': 35, 'priority': 36, 'patterns': ["FSSDD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'fireball', 'tags': []},
            {'id': 36, 'priority': 37, 'patterns': ["DFFDD", "WDDc"], 'default_target': 'opponent', 'duration': 1,
                'code': 'lightning_bolt', 'tags': []},
            {'id': 38, 'priority': 38, 'patterns': ["PWPFSSSD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'finger_of_death', 'tags': []},
            {'id': 39, 'priority': 39, 'patterns': ["SWWc"], 'default_target': 'nobody', 'duration': 1,
                'code': 'fire_storm', 'tags': ["storm", ]},
            {'id': 40, 'priority': 40, 'patterns': ["WSSc"], 'default_target': 'nobody', 'duration': 1,
                'code': 'ice_storm', 'tags': ["storm", ]}
        ]
        # fmt: on

    def get_spell_definition_by_id(self, spell_id: int) -> SpellDefinition | dict:
        """Get spell definition by ID.

        Arguments:
            spell_id (int): spell ID

        Returns:
            dict: spell definition, if found
        """
        for spell_definition in self.spell_definitions:
            if spell_definition['id'] == spell_id:
                return spell_definition

        return {}

    def get_new_spell_by_id(self, spell_id: int) -> Spell | None:
        """Return a spell template using spell definition found by spell_id.

        Arguments:
            spell_id (id): spell ID

        Returns:
            obj or None: Spell object if spell definition is found; None otherwise
        """
        spell_definition = self.get_spell_definition_by_id(spell_id)

        if not spell_definition:
            return None

        new_spell = Spell(
            spell_definition['id'],
            spell_definition['priority'],
            spell_definition['patterns'],
            spell_definition['default_target'],
            spell_definition['duration'],
            self.dictionary,
        )
        return new_spell

    def get_ids_spells_permanentable(self) -> list[int]:
        """Return a list of spell IDs that can be made permanent.

        List of permanentable spells:
            Haste, Protection, Paralysis, Amnesia, Confusion, Fear, Charm Person,
            Blindness, Invisibility, Permanency, Delay Effect

        Returns:
            list: IDs of spells
        """
        return self.get_ids_spells_by_tag('permanentable')

    def get_ids_summons(self) -> list[int]:
        """Return a list of spell IDs that summon monsters.

        Returns:
            list: IDs of spells
        """
        return self.get_ids_spells_by_tag('summon')

    def get_ids_banked_summon_targets(self, match_data: 'DefaultMatchData') -> list[int]:
        """Return the banked summon IDs worth offering as targets this turn.

        A banked summon ID reaches the monster its participant's banked summon spell makes on the turn it is fired.
        Any living participant holding a banked summon as the turn opens may fire it this turn, so their banked summon
        ID is listed (for spell targets and attack orders); the holder decides, so the list is the same for every
        viewer. A summon banked this turn is not held yet when the turn opens, so it is not listed.

        Arguments:
            match_data (object): DefaultMatchData instance, match data

        Returns:
            list: banked summon IDs, in participant order
        """
        ids = []
        for p in match_data.participant_list:
            # The dead fire nothing
            if not p.is_alive:
                continue
            delayed_spell = p.get_delayed_spell(match_data.current_turn)
            # Nothing banked
            if delayed_spell is None:
                continue
            # A banked summon (elementals included)
            if delayed_spell.id in self.get_ids_summons():
                ids.append(p.banked_summon_id)
        return ids

    def get_ids_mindspells(self) -> list[int]:
        """Return a list of spell IDs that are considered mind spells.

        Mind spells:
            Paralysis, Amnesia, Fear, Confusion, Charm Monster, Charm Person

        Returns:
            list: IDs of spells
        """
        return self.get_ids_spells_by_tag('mindspell')

    def get_ids_spells_storms(self) -> list[int]:
        """Return a list of spell IDs that are considered storms.

        Storms:
            Fire Storm, Ice Storm

        Returns:
            list: IDs of spells
        """
        return self.get_ids_spells_by_tag('storm')

    def get_ids_spells_dispel_magic(self) -> list[int]:
        """Return a list of spell IDs that are considered Dispel Magic.

        Returns:
            list: IDs of spells
        """
        return [self.get_id_spell_by_code('dispel_magic')]

    def get_ids_spells_fire_storm(self) -> list[int]:
        """Return a list of spell IDs that are considered Fire Storm.

        Returns:
            list: IDs of spells
        """
        return [self.get_id_spell_by_code('fire_storm')]

    def get_ids_spells_ice_storm(self) -> list[int]:
        """Return a list of spell IDs that are considered Ice Storm.

        Returns:
            list: IDs of spells
        """
        return [self.get_id_spell_by_code('ice_storm')]

    def effect_paralysis(self, gesture: str) -> str:
        """Filter gestures according to ruleset's Paralysis effect.

        Arguments:
            gesture (string): gesture to be filtered

        Returns:
            new_gesture (string): filtered gesture
        """
        new_gesture = gesture.translate(gesture.maketrans(self.gesture_dict_paralysis))
        return new_gesture

    def effect_fear(self, gesture: str) -> str:
        """Filter gestures according to Fear effect.

        Arguments:
            gesture (string): gesture to be filtered

        Returns:
            new_gesture (string): filtered gesture
        """
        new_gesture = gesture.translate(gesture.maketrans(self.gesture_dict_fear))
        return new_gesture

    def log_effects_bot(self, match_orders: 'DefaultOrders', match_data: 'DefaultMatchData') -> None:
        """Log messages related to effects that are checked at the Beginning of the Turn.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
            match_data (object): DefaultMatchData instance, match data
        """
        # Save visibility-related effects to states to keep them intact till EOT
        # This is used if the effect is removed or dispelled mid-turn
        for participant_id in match_data.get_ids_participants():
            p = match_data.get_participant_by_id(participant_id)
            if p is None:
                continue
            if p.affected_by_blindness(match_data.current_turn):
                p.states[match_data.current_turn]['blind'] = 1
            if p.affected_by_invisibility(match_data.current_turn):
                p.states[match_data.current_turn]['invisible'] = 1
            if p.affected_by_timestop(match_data.current_turn):
                p.states[match_data.current_turn]['outatime'] = 1

        # Log entries for timestopped and hasted turns
        if match_data.is_current_turn_timestopped():
            match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectTimeStop')
        if match_data.is_current_turn_hasted():
            match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectHaste')

        # Check other turn effects
        # Ignore all effects on timestopped turn
        if not match_data.is_current_turn_timestopped():
            for participant_id in match_data.get_ids_participants():
                p = match_data.get_participant_by_id(participant_id)
                if p is None or not match_data.get_participant_turn_active_status(participant_id):
                    continue

                # Get the last turn the participant made gesture in
                prev_turn = match_data.get_turn_last_played(participant_id, match_data.current_turn)
                # Check participant for Disease and Poison
                if p.affected_by_disease(match_data.current_turn) and not match_data.is_current_turn_hasted():
                    strtmp = 'effectSickness' + str(p.effects[match_data.current_turn]['Disease'])
                    match_data.add_log_entry(match_data.LOG_DAMAGE_AND_POISON, strtmp, actor_id=p.id)
                if p.affected_by_poison(match_data.current_turn) and not match_data.is_current_turn_hasted():
                    strtmp = 'effectSickness' + str(p.effects[match_data.current_turn]['Poison'])
                    match_data.add_log_entry(match_data.LOG_DAMAGE_AND_POISON, strtmp, actor_id=p.id)

                # Check participant for mindspells
                if self.is_paralysis_acting(match_data, p):
                    if p.states[match_data.current_turn]['paralyzed_hand_id'] == p.get_lh_id():
                        hand_type = Actor.PLAYER_LEFT_HAND_ID
                    # Otherwise the right hand, as in determine_gestures (also for a hand that isn't the victim's)
                    else:
                        hand_type = Actor.PLAYER_RIGHT_HAND_ID
                    match_data.add_log_entry(
                        match_data.LOG_MINDSPELLS,
                        'effectParalysis1',
                        actor_id=p.id,
                        target_id=p.id,
                        hand_type=hand_type,
                    )
                if p.affected_by_amnesia(match_data.current_turn):
                    match_data.add_log_entry(match_data.LOG_MINDSPELLS, 'effectAmnesia1', actor_id=p.id, target_id=p.id)
                if p.affected_by_fear(match_data.current_turn):
                    match_data.add_log_entry(match_data.LOG_MINDSPELLS, 'effectFear1', actor_id=p.id, target_id=p.id)
                if p.affected_by_confusion(match_data.current_turn):
                    if p.states[match_data.current_turn]['confused_hand_id'] == Actor.PLAYER_LEFT_HAND_ID:
                        hand_type = Actor.PLAYER_LEFT_HAND_ID
                    else:
                        hand_type = Actor.PLAYER_RIGHT_HAND_ID
                    if p.affected_by_confusion_permanent(match_data.current_turn) and p.affected_by_confusion_permanent(
                        prev_turn
                    ):
                        match_data.add_log_entry(
                            match_data.LOG_MINDSPELLS,
                            'effectConfusion5',
                            actor_id=p.id,
                            target_id=p.id,
                            hand_type=hand_type,
                            pronoun_owner_id=p.id,
                        )
                    elif p.states[match_data.current_turn]['confused_same_gestures']:
                        match_data.add_log_entry(
                            match_data.LOG_MINDSPELLS,
                            'effectConfusion2',
                            actor_id=p.id,
                            target_id=p.id,
                            pronoun_owner_id=p.id,
                        )
                    else:
                        match_data.add_log_entry(
                            match_data.LOG_MINDSPELLS,
                            'effectConfusion1',
                            actor_id=p.id,
                            target_id=p.id,
                            hand_type=hand_type,
                            pronoun_owner_id=p.id,
                        )
                if self.is_charm_person_acting(match_data, p):
                    if p.states[match_data.current_turn]['charmed_hand_id'] == p.get_lh_id():
                        hand_type = Actor.PLAYER_LEFT_HAND_ID
                    # Otherwise the right hand (determine_gestures stores one of the victim's hands)
                    else:
                        hand_type = Actor.PLAYER_RIGHT_HAND_ID
                    if p.states[match_data.current_turn]['charmed_same_gestures']:
                        match_data.add_log_entry(
                            match_data.LOG_MINDSPELLS,
                            'effectCharmPerson2',
                            actor_id=p.id,
                            target_id=p.id,
                            pronoun_owner_id=p.id,
                        )
                    else:
                        match_data.add_log_entry(
                            match_data.LOG_MINDSPELLS,
                            'effectCharmPerson1',
                            actor_id=p.id,
                            target_id=p.id,
                            hand_type=hand_type,
                            pronoun_owner_id=p.id,
                        )

    def log_gesture_messages(self, match_data: 'DefaultMatchData') -> None:
        """Log messages related to shown gestures.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
        """
        for participant_id in match_data.get_ids_participants_active():
            p = match_data.get_participant_by_id(participant_id)
            if p is None:
                continue
            # For each participant taking action this turn get gestures
            gesture_lh = match_data.get_gesture_last(participant_id, Actor.PLAYER_LEFT_HAND_ID)
            gesture_rh = match_data.get_gesture_last(participant_id, Actor.PLAYER_RIGHT_HAND_ID)
            # Get respective unformatted text strings
            gesture_texts = match_data.get_gesture_log_entry(gesture_lh, gesture_rh)
            # Log entried for LH (and RH if available)
            # Under Bartle's rules, RH is omitted in case of a clap
            match_data.add_log_entry(
                match_data.LOG_GESTURE,
                gesture_texts[0],
                actor_id=p.id,
                pronoun_owner_id=p.id,
                hand_type=Actor.PLAYER_LEFT_HAND_ID,
            )
            if gesture_texts[1]:
                match_data.add_log_entry(
                    match_data.LOG_GESTURE,
                    gesture_texts[1],
                    actor_id=p.id,
                    pronoun_owner_id=p.id,
                    hand_type=Actor.PLAYER_RIGHT_HAND_ID,
                )

    def is_paralysis_acting(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> bool:
        """Return whether Paralysis sets one of the participant's hands this turn.

        Shared by determine_gestures and get_paralysis_victims, so the turn and the order options read one rule.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the victim

        Returns:
            bool: True if Paralysis acts on the participant this turn
        """
        # No effects on a time-stopped turn
        if match_data.is_current_turn_timestopped():
            return False
        # The victim makes no gestures this turn
        if p.id not in match_data.get_ids_participants_active():
            return False
        # Not paralyzed
        if not p.affected_by_paralysis(match_data.current_turn):
            return False
        # The caster is dead or does not act this turn (a hasted or time-stopped turn)
        if p.states[match_data.current_turn]['paralyzed_by_id'] not in match_data.get_ids_participants_active():
            return False
        return True

    def get_paralysis_hand_carried(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> int:
        """Return the hand Paralysis keeps from the turn before, or 0 if the caster picks the hand this turn.

        Paralysis rule: a caster who paralyzed the participant on the turn before keeps paralyzing the same hand.
        To be read when Paralysis acts (is_paralysis_acting).

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the victim

        Returns:
            int: hand ID, or 0
        """
        caster_now = p.states[match_data.current_turn]['paralyzed_by_id']
        caster_before = p.states[match_data.current_turn - 1]['paralyzed_by_id']
        # A different caster (or none) on the turn before: the caster picks
        if caster_now != caster_before:
            return 0
        # The same caster: the hand paralyzed on the turn before (0 if none was stored)
        hand_id: int = p.states[match_data.current_turn - 1]['paralyzed_hand_id']
        return hand_id

    def is_charm_person_acting(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> bool:
        """Return whether Charm Person sets one of the participant's hands this turn.

        Shared by determine_gestures and get_charm_person_victims, so the turn and the order options read one rule.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the victim

        Returns:
            bool: True if Charm Person acts on the participant this turn
        """
        # No effects on a time-stopped turn
        if match_data.is_current_turn_timestopped():
            return False
        # The victim makes no gestures this turn
        if p.id not in match_data.get_ids_participants_active():
            return False
        # Not charmed
        if not p.affected_by_charm_person(match_data.current_turn):
            return False
        # The caster is dead or does not act this turn (a hasted or time-stopped turn)
        if p.states[match_data.current_turn]['charmed_by_id'] not in match_data.get_ids_participants_active():
            return False
        return True

    def is_charm_person_carried(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> bool:
        """Return whether Charm Person repeats the hand and gesture of the participant's last played turn.

        Permanency rule: a permanent Charm Person repeats its first effect, so the charmer picks only on its first
        turn. To be read when Charm Person acts (is_charm_person_acting).

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the victim

        Returns:
            bool: True if the charm is repeated
        """
        prev_turn = match_data.get_turn_last_played(p.id, match_data.current_turn)
        # Not permanent this turn
        if not p.affected_by_charm_person_permanent(match_data.current_turn):
            return False
        # Not permanent yet on the last played turn: this is its first turn
        if not p.affected_by_charm_person_permanent(prev_turn):
            return False
        return True

    def get_charm_person_hand_carried(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> int:
        """Return the hand a repeated Charm Person sets: the hand stored on the participant's last played turn.

        To be read when the charm is repeated (is_charm_person_carried).

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the victim

        Returns:
            int: hand ID (the participant's left or right hand)
        """
        prev_turn = match_data.get_turn_last_played(p.id, match_data.current_turn)
        # The left hand was stored: the left hand is repeated
        if p.states[prev_turn]['charmed_hand_id'] == p.lh_id:
            return p.lh_id
        # Otherwise the right hand (also when no hand was stored, as determine_gestures does)
        return p.rh_id

    def is_confusion_carried(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> bool:
        """Return whether Confusion repeats the hand and gesture of the participant's last played turn.

        Permanency rule: a permanent Confusion repeats its first effect.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the participant

        Returns:
            bool: True if the confusion is repeated
        """
        prev_turn = match_data.get_turn_last_played(p.id, match_data.current_turn)
        # Not permanent this turn
        if not p.affected_by_confusion_permanent(match_data.current_turn):
            return False
        # Not permanent yet on the last played turn: this is its first turn
        if not p.affected_by_confusion_permanent(prev_turn):
            return False
        return True

    def get_gesture_repeated(self, match_data: 'DefaultMatchData', p: DefaultParticipant, hand_type: int) -> str:
        """Return the gesture a hand showed on the participant's last played turn, as an effect repeats it.

        Read by Paralysis (before its gesture table), Amnesia and a repeated Charm Person.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the participant
            hand_type (int): Actor.PLAYER_LEFT_HAND_ID or Actor.PLAYER_RIGHT_HAND_ID

        Returns:
            str: the gesture
        """
        prev_turn = match_data.get_turn_last_played(p.id, match_data.current_turn)
        # Anti-Spell does not erase the repeated gesture
        respect_antispell = False
        gesture: str = match_data.get_gesture_filtered(p.id, prev_turn, hand_type, respect_antispell)
        return gesture

    def get_gesture_options(
        self, match_data: 'DefaultMatchData', participant_id: int
    ) -> tuple[list[str], list[str]] | None:
        """Return, as the turn opens, the gestures whose choice can count for each of the participant's hands.

        Follows determine_gestures, effect by effect. A hand an effect sets to a known gesture gets that one gesture.
        A hand an effect may set to a gesture not known yet (Paralysis or Charm Person when the caster picks,
        Confusion when not repeated) keeps its options: the choice counts if the effect lands elsewhere.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            participant_id (int): ID of the participant

        Returns:
            tuple: (left hand options, right hand options), each a list of gestures from valid_gestures: one gesture
                when it is forced, an empty list when the hand copies the other hand; None if the participant
                makes no gestures this turn
        """
        # The participant makes no gestures this turn (dead, or sits out a hasted or time-stopped turn)
        if participant_id not in match_data.get_ids_participants_active():
            return None
        p = match_data.require_participant(participant_id)
        options_lh = list(self.valid_gestures)
        options_rh = list(self.valid_gestures)
        # No effects on a time-stopped turn
        if match_data.is_current_turn_timestopped():
            return options_lh, options_rh
        # Paralysis keeps the hand of the turn before: that hand shows the Paralysis outcome of its last gesture
        if self.is_paralysis_acting(match_data, p):
            hand_carried = self.get_paralysis_hand_carried(match_data, p)
            if hand_carried == p.lh_id:
                prev_gesture = self.get_gesture_repeated(match_data, p, Actor.PLAYER_LEFT_HAND_ID)
                options_lh = [self.effect_paralysis(prev_gesture)]
            # Any other stored hand is the right hand, as in determine_gestures
            elif hand_carried:
                prev_gesture = self.get_gesture_repeated(match_data, p, Actor.PLAYER_RIGHT_HAND_ID)
                options_rh = [self.effect_paralysis(prev_gesture)]
        # Amnesia: both hands repeat their last gestures
        if p.affected_by_amnesia(match_data.current_turn):
            options_lh = [self.get_gesture_repeated(match_data, p, Actor.PLAYER_LEFT_HAND_ID)]
            options_rh = [self.get_gesture_repeated(match_data, p, Actor.PLAYER_RIGHT_HAND_ID)]
        # Fear: gestures pass the Fear table
        if p.affected_by_fear(match_data.current_turn):
            options_lh = self.get_options_feared(options_lh)
            options_rh = self.get_options_feared(options_rh)
        # A repeated Confusion: its hand shows the confused gesture of the last played turn
        if self.is_confusion_carried(match_data, p):
            prev_turn = match_data.get_turn_last_played(p.id, match_data.current_turn)
            if p.states[prev_turn]['confused_hand_id'] == Actor.PLAYER_LEFT_HAND_ID:
                options_lh = [p.states[prev_turn]['confused_gesture']]
            else:
                options_rh = [p.states[prev_turn]['confused_gesture']]
        # A repeated Charm Person: its hand repeats its last gesture
        if self.is_charm_person_acting(match_data, p):
            if self.is_charm_person_carried(match_data, p):
                if self.get_charm_person_hand_carried(match_data, p) == p.lh_id:
                    options_lh = [self.get_gesture_repeated(match_data, p, Actor.PLAYER_LEFT_HAND_ID)]
                else:
                    options_rh = [self.get_gesture_repeated(match_data, p, Actor.PLAYER_RIGHT_HAND_ID)]
        return options_lh, options_rh

    def get_options_feared(self, options: list[str]) -> list[str]:
        """Return the gesture options of a hand under Fear.

        Arguments:
            options (list): the hand's options before Fear

        Returns:
            list: the Fear outcome of a forced gesture, or the gestures a participant under Fear can make
        """
        # A forced gesture passes the Fear table
        if len(options) == 1:
            return [self.effect_fear(options[0])]
        # A free hand: the gestures a participant under Fear can make
        return self.valid_gestures_feared

    def get_paralysis_victims(self, match_data: 'DefaultMatchData', caster_id: int) -> dict[int, int]:
        """Return the participants whose hand the caster's Paralysis sets this turn, as the turn opens.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            caster_id (int): ID of the participant who cast the Paralysis

        Returns:
            dict: victim's participant ID -> the hand ID Paralysis keeps from the turn before, or 0 if the caster
                picks the hand now (paralyzeOrders). Victims the effect doesn't act on this turn are left out.
        """
        victims = {}
        for p in match_data.participant_list:
            # Paralysis doesn't act on the participant this turn
            if not self.is_paralysis_acting(match_data, p):
                continue
            # Paralyzed by someone else
            if p.states[match_data.current_turn]['paralyzed_by_id'] != caster_id:
                continue
            victims[p.id] = self.get_paralysis_hand_carried(match_data, p)
        return victims

    def get_charm_person_victims(self, match_data: 'DefaultMatchData', caster_id: int) -> dict[int, int]:
        """Return the participants whose hand the caster's Charm Person sets this turn, as the turn opens.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            caster_id (int): ID of the participant who cast the Charm Person

        Returns:
            dict: victim's participant ID -> the hand ID a permanent Charm Person repeats (with the gesture that
                hand showed on the victim's last played turn), or 0 if the caster picks the hand and gesture now
                (charmOrders). Victims the effect doesn't act on this turn are left out.
        """
        victims = {}
        for p in match_data.participant_list:
            # Charm Person doesn't act on the participant this turn
            if not self.is_charm_person_acting(match_data, p):
                continue
            # Charmed by someone else
            if p.states[match_data.current_turn]['charmed_by_id'] != caster_id:
                continue
            # The caster picks now
            if not self.is_charm_person_carried(match_data, p):
                victims[p.id] = 0
                continue
            victims[p.id] = self.get_charm_person_hand_carried(match_data, p)
        return victims

    def determine_gestures(self, match_orders: 'DefaultOrders', match_data: 'DefaultMatchData') -> None:
        """Determine participants gesture for the turn.

        Based on the orders and effects they are affected with.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
            match_data (object): DefaultMatchData instance, match data
        """
        for participant_id in match_data.get_ids_participants_active():
            # For each participant consider their orders
            p = match_data.get_participant_by_id(participant_id)
            if p is None:
                continue

            order = match_orders.search_orders(match_data.match_id, match_data.current_turn, participant_id)
            if order is None:
                # raise Exception('No orders = no gestures')
                continue
            gesture_lh = order.gesture_lh
            gesture_rh = order.gesture_rh
            # We ignore all effects on timestop turn,
            # so we check only normal and hasted turns here
            if not match_data.is_current_turn_timestopped():
                # Get the last turn the participant made gesture in
                prev_turn = match_data.get_turn_last_played(participant_id, match_data.current_turn)
                # Paralysis acts if its caster acts this turn (see is_paralysis_acting)
                if self.is_paralysis_acting(match_data, p):
                    # If participant is affected by Para, alter gestures in
                    # paralysed hand using spellbook rules
                    hand_carried = self.get_paralysis_hand_carried(match_data, p)
                    if hand_carried:
                        p.states[match_data.current_turn]['paralyzed_hand_id'] = hand_carried
                    else:
                        order_opponent = match_orders.search_orders(
                            match_data.match_id,
                            match_data.current_turn,
                            p.states[match_data.current_turn]['paralyzed_by_id'],
                        )
                        if order_opponent and p.id in order_opponent.paralyze_orders:
                            p.states[match_data.current_turn]['paralyzed_hand_id'] = order_opponent.paralyze_orders[
                                p.id
                            ]
                        else:
                            # No paralyze order for this victim: the right hand is paralyzed
                            p.states[match_data.current_turn]['paralyzed_hand_id'] = p.rh_id
                    # The paralyzed hand shows the Paralysis outcome of its last gesture (get_gesture_repeated)
                    if p.states[match_data.current_turn]['paralyzed_hand_id'] == p.get_lh_id():
                        prev_gesture = self.get_gesture_repeated(match_data, p, Actor.PLAYER_LEFT_HAND_ID)
                        gesture_lh = self.effect_paralysis(prev_gesture)
                    # elif paralyzeHandID == p.get_rh_id():
                    else:
                        prev_gesture = self.get_gesture_repeated(match_data, p, Actor.PLAYER_RIGHT_HAND_ID)
                        gesture_rh = self.effect_paralysis(prev_gesture)
                if p.affected_by_amnesia(match_data.current_turn):
                    # If participant is affected by Amnesia, for both hands
                    # use their previous gestures (get_gesture_repeated)
                    gesture_lh = self.get_gesture_repeated(match_data, p, Actor.PLAYER_LEFT_HAND_ID)
                    gesture_rh = self.get_gesture_repeated(match_data, p, Actor.PLAYER_RIGHT_HAND_ID)
                if p.affected_by_fear(match_data.current_turn):
                    # If participant is affected by Fear, alter gestures in
                    # both hands using spellbook rules
                    gesture_lh = self.effect_fear(gesture_lh)
                    gesture_rh = self.effect_fear(gesture_rh)
                if p.affected_by_confusion(match_data.current_turn):
                    # If participant is permanently confused, the effect is repeated from the previous turn
                    if self.is_confusion_carried(match_data, p):
                        p.states[match_data.current_turn]['confused_hand_id'] = p.states[prev_turn]['confused_hand_id']
                        p.states[match_data.current_turn]['confused_gesture'] = p.states[prev_turn]['confused_gesture']
                    else:
                        # If participant is affected by Confusion,
                        # their random hand does a random gesture ['C', 'D', 'F', 'P', 'S', 'W']
                        rng = match_data.get_rng('confusion', match_data.match_id, match_data.current_turn, p.id)
                        p.states[match_data.current_turn]['confused_hand_id'] = rng.choice(
                            [Actor.PLAYER_LEFT_HAND_ID, Actor.PLAYER_RIGHT_HAND_ID]
                        )
                        p.states[match_data.current_turn]['confused_gesture'] = rng.choice(
                            ['C', 'D', 'F', 'P', 'S', 'W']
                        )
                    if p.states[match_data.current_turn]['confused_hand_id'] == Actor.PLAYER_LEFT_HAND_ID:
                        if gesture_lh == p.states[match_data.current_turn]['confused_gesture']:
                            p.states[match_data.current_turn]['confused_same_gestures'] = True
                        else:
                            gesture_lh = p.states[match_data.current_turn]['confused_gesture']
                    else:
                        if gesture_rh == p.states[match_data.current_turn]['confused_gesture']:
                            p.states[match_data.current_turn]['confused_same_gestures'] = True
                        else:
                            gesture_rh = p.states[match_data.current_turn]['confused_gesture']
                # Charm Person acts if its caster acts this turn (see is_charm_person_acting)
                if self.is_charm_person_acting(match_data, p):
                    # If participant is permanently charmed, the effect is repeated from the previous turn
                    if self.is_charm_person_carried(match_data, p):
                        p.states[match_data.current_turn]['charmed_hand_id'] = p.states[prev_turn]['charmed_hand_id']
                        # The hand repeats its last gesture (get_gesture_repeated, as with Paralysis and Amnesia)
                        if p.states[match_data.current_turn]['charmed_hand_id'] == p.lh_id:
                            gesture_lh = self.get_gesture_repeated(match_data, p, Actor.PLAYER_LEFT_HAND_ID)
                        else:
                            gesture_rh = self.get_gesture_repeated(match_data, p, Actor.PLAYER_RIGHT_HAND_ID)
                    else:
                        # If participant is affected by Charm Person, use gesture
                        # selected by charmer for selected hand
                        order_opponent = match_orders.search_orders(
                            match_data.match_id,
                            match_data.current_turn,
                            p.states[match_data.current_turn]['charmed_by_id'],
                        )
                        if order_opponent and p.id in order_opponent.charm_orders:
                            charm_order = order_opponent.charm_orders[p.id]
                            if charm_order[0] == p.lh_id:
                                p.states[match_data.current_turn]['charmed_hand_id'] = p.lh_id
                                if charm_order[1] == gesture_lh:
                                    p.states[match_data.current_turn]['charmed_same_gestures'] = True
                                gesture_lh = charm_order[1]
                            elif charm_order[0] == p.rh_id:
                                p.states[match_data.current_turn]['charmed_hand_id'] = p.rh_id
                                if charm_order[1] == gesture_rh:
                                    p.states[match_data.current_turn]['charmed_same_gestures'] = True
                                gesture_rh = charm_order[1]
                            else:
                                p.states[match_data.current_turn]['charmed_hand_id'] = p.rh_id
                                gesture_rh = '-'
                        else:
                            # No charm order for this victim: as for an unknown hand, the right hand makes no gesture
                            p.states[match_data.current_turn]['charmed_hand_id'] = p.rh_id
                            gesture_rh = '-'
            # Save updated gestures
            match_data.add_gestures(participant_id, match_data.current_turn, gesture_lh, gesture_rh)

    def make_precast_target_checks(
        self,
        spell: Spell,
        match_data: 'DefaultMatchData',
        check_blindness: bool = True,
        check_invisibility: bool = True,
        check_mmirror: bool = True,
        search_alive_only: bool = True,
    ) -> None:
        """Make pre-cast checks for the spell target.

        The first type of checks is checking target ID (hand, monster, participant) and getting target object.
        The second type of checks is target visibility and mirrors.

        Arguments:
            spell (object): Spell Instance, spell to be checked
            match_data (object): DefaultMatchData instance, match data
            check_blindness (bool, optional): flag to check Blindness
            check_invisibility (bool, optional): flag to check Invisibililty
            check_mmirror (bool, optional): flag to check Magic Mirror
            search_alive_only (bool, optional): flag to search for alive actors only
        """
        # For timestopped turns all existing effects are ignored.
        if match_data.is_current_turn_timestopped():
            check_blindness = False
            check_invisibility = False
            check_mmirror = False

        caster = match_data.require_actor(spell.caster_id)
        spell.orders_by_id = caster.id
        target: DefaultParticipant | DefaultMonster | None = None

        if spell.target_id in match_data.get_ids_participants(search_alive_only):
            # target is a participant
            target = match_data.require_participant(spell.target_id, search_alive_only)
            if not spell.flags['delayed']:
                match_data.add_log_entry(
                    match_data.LOG_SPELLCAST,
                    'castGenericPoM',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
            else:
                match_data.add_log_entry(
                    match_data.LOG_SPELLCAST,
                    'castDelayedPoM',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
        elif spell.target_id in match_data.get_ids_monsters(search_alive_only):
            # target is a monster
            target = match_data.require_monster(spell.target_id, search_alive_only)
            if not spell.flags['delayed']:
                match_data.add_log_entry(
                    match_data.LOG_SPELLCAST,
                    'castGenericPoM',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
            else:
                match_data.add_log_entry(
                    match_data.LOG_SPELLCAST,
                    'castDelayedPoM',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
        elif spell.target_id in match_data.get_ids_hands():
            # target is a hand: its ID is the owner's ID x DATA_HAND_ID_OFFSET + the hand type (see set_hands_ids).
            # A fired banked spell never comes here (see check_delayed_spell_target).
            hand_type = Actor.PLAYER_NO_HAND_ID
            if spell.target_id % match_data.DATA_HAND_ID_OFFSET == Actor.PLAYER_LEFT_HAND_ID:
                hand_type = Actor.PLAYER_LEFT_HAND_ID
            elif spell.target_id % match_data.DATA_HAND_ID_OFFSET == Actor.PLAYER_RIGHT_HAND_ID:
                hand_type = Actor.PLAYER_RIGHT_HAND_ID
            handowner = match_data.require_participant(spell.target_id // match_data.DATA_HAND_ID_OFFSET)
            match_data.add_log_entry(
                match_data.LOG_SPELLCAST,
                'castGenericHand',
                actor_id=caster.id,
                spell_id=spell.id,
                target_id=handowner.id,
                pronoun_owner_id=handowner.id,
                hand_type=hand_type,
            )
        elif spell.target_id in match_data.get_ids_banked_summons():
            # Delay Effect: target is the monster the owner's banked summon makes this turn (see set_hands_ids).
            # A fired banked spell never comes here either.
            summoner = match_data.require_participant(spell.target_id // match_data.DATA_HAND_ID_OFFSET)
            match_data.add_log_entry(
                match_data.LOG_SPELLCAST,
                'castGenericBankedSummon',
                actor_id=caster.id,
                spell_id=spell.id,
                target_id=summoner.id,
                pronoun_owner_id=summoner.id,
            )
        else:
            # target is incorrect or nobody
            spell.target_id = 0
            if not spell.flags['delayed']:
                match_data.add_log_entry(
                    match_data.LOG_SPELLCAST, 'castGenericNobody', actor_id=caster.id, spell_id=spell.id
                )
            else:
                match_data.add_log_entry(
                    match_data.LOG_SPELLCAST, 'castDelayedNobody', actor_id=caster.id, spell_id=spell.id
                )

        # Blindness checked for participants, monsters, hands and banked summons
        if (
            spell.target_id != 0
            and (spell.caster_id != spell.target_id)
            and check_blindness
            and caster.affected_by_blindness(match_data.current_turn)
        ):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMissesBlindness',
                actor_id=caster.id,
                spell_id=spell.id,
                target_id=spell.target_id,
            )
            spell.target_id = 0
        # Invisibility checked for participants and monsters
        elif (
            target is not None
            and (spell.caster_id != spell.target_id)
            and check_invisibility
            and target.affected_by_invisibility(match_data.current_turn)
        ):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMissesInvisibility',
                actor_id=caster.id,
                spell_id=spell.id,
                target_id=target.id,
            )
            spell.target_id = 0
        # Magic Mirror checked for participants and monsters
        elif (
            target is not None
            and (spell.caster_id != spell.target_id)
            and check_mmirror
            and target.affected_by_mmirror(match_data.current_turn)
        ):
            if target.affected_by_blindness(match_data.current_turn):
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS,
                    'castReflectedBlindness',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
                spell.target_id = 0
            elif caster.affected_by_invisibility(match_data.current_turn):
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS,
                    'castReflectedInvisibility',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
                spell.target_id = 0
            elif caster.affected_by_mmirror(match_data.current_turn):
                # Reflected spell meets a Magic Mirror on its caster. Undefined under Bartle's rules;
                # RavenBlack's Warlocks ignores the caster's mirror (the reflected spell lands).
                # Here this is treated as endless reflection: the spell is cast at nobody in the end.
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS,
                    'castReflectedInfinite',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
                spell.target_id = 0
            else:
                # The caster stays the same (charges like Clap of Lightning, summoner hands and log names
                # belong to whoever made the gestures). Orders for the effect (Paralysis, Charm Person)
                # are given by the mirrored participant, or by the mirrored monster's controller.
                # This is 0 for an elemental, a dead ID for an orphaned monster, but it is on effect side to check.
                if isinstance(target, DefaultParticipant):
                    spell.orders_by_id = target.id
                else:
                    spell.orders_by_id = target.controller_id
                spell.target_id = caster.id
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS,
                    'castReflected',
                    actor_id=caster.id,
                    spell_id=spell.id,
                    target_id=target.id,
                )
        spell.resolve = True

    def select_spells_for_stack(self, match_orders: 'DefaultOrders', match_data: 'DefaultMatchData') -> None:
        """Select spells to be cast this turn by this participant.

        Select from which they theoretically could cast based on their spellflow.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
            match_data (object): DefaultMatchData instance, match data
        """
        for participant_id in match_data.get_ids_participants_active():
            player_orders = match_orders.search_orders(match_data.match_id, match_data.current_turn, participant_id)
            if player_orders is None:
                # raise Exception('No orders = no spells for stack')
                continue
            cast_spell_lh = None
            cast_spell_rh = None
            cast_spell_bh = None
            # If participant ordered to cast a spell with a specific ID
            # search for it in the heap for each hand
            if player_orders.order_spell_lh > 0:
                cast_spell_lh = self.search_spell_set_by_id(
                    Actor.PLAYER_LEFT_HAND_ID, player_orders.order_spell_lh, player_orders.participant_id
                )
            if player_orders.order_spell_rh > 0:
                cast_spell_rh = self.search_spell_set_by_id(
                    Actor.PLAYER_RIGHT_HAND_ID, player_orders.order_spell_rh, player_orders.participant_id
                )

            # A two-handed spell ordered for either hand occupies both hands:
            # it is cast once, and the other hand's order is ignored.
            # If both hands ordered different two-handed spells, the LH order wins.
            for ordered_spell in [cast_spell_lh, cast_spell_rh]:
                if ordered_spell is not None and ordered_spell.used_pattern['hands_required'] == 2:
                    cast_spell_bh = ordered_spell
                    cast_spell_lh = None
                    cast_spell_rh = None
                    break

            # If no valid orders were given, start selecting the spell from heap(s)
            # based on the following criteria:
            # - number of hands required (2-handed get priority over 1-handed)
            # - length of spell pattern (longer gets priority)
            # This way WPP is cast over P, PWPWWc over SWWc, and DWWFWD over DFWFd.
            # check if we can cast a spell from both hands
            if (cast_spell_bh is None) and (cast_spell_lh is None) and (cast_spell_rh is None):
                cast_spell_bh = self.search_spell_set_by_length(
                    Actor.PLAYER_LEFT_HAND_ID, cast_spell_bh, 2, player_orders.participant_id
                )
                cast_spell_bh = self.search_spell_set_by_length(
                    Actor.PLAYER_RIGHT_HAND_ID, cast_spell_bh, 2, player_orders.participant_id
                )
            # we cannot cast anything from BH and nothing pre-selected for LH
            if (cast_spell_bh is None) and (cast_spell_lh is None):
                cast_spell_lh = self.search_spell_set_by_length(
                    Actor.PLAYER_LEFT_HAND_ID, cast_spell_lh, 1, player_orders.participant_id
                )
            # we cannot cast anything from BH and nothing pre-selected for RH
            if (cast_spell_bh is None) and (cast_spell_rh is None):
                cast_spell_rh = self.search_spell_set_by_length(
                    Actor.PLAYER_RIGHT_HAND_ID, cast_spell_rh, 1, player_orders.participant_id
                )

            if cast_spell_lh:
                # If the spell was selected, choose it's target.
                cast_spell_lh.target_id = self.select_spell_target(
                    player_orders.order_target_lh,
                    cast_spell_lh.default_target,
                    player_orders.participant_id,
                    match_data,
                    search_alive_only=self.SPELL_TARGET_ALIVE_ONLY,
                )
                cast_spell_lh.caster_id = player_orders.participant_id
                cast_spell_lh.cast_turn = match_data.current_turn
                caster = match_data.require_participant(cast_spell_lh.caster_id)
                # Check if it should be made permanent.
                # Permanency rule: one attempt. The order uses Permanency up once the hand casts a spell, even a spell
                # that can't be made permanent. An order for a hand that casts no spell is ignored (it never gets here).
                if (caster.affected_by_permanency(match_data.current_turn)) and (
                    player_orders.make_spell_permanent == caster.lh_id
                ):
                    # Only some spells can be made permanent; the attempt is used up either way
                    if cast_spell_lh.id in self.get_ids_spells_permanentable():
                        cast_spell_lh.duration = match_data.DATA_PERMANENT_DURATION
                    caster.effects[match_data.current_turn]['Permanency'] = 0
                    match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectPermanency', actor_id=caster.id)
                # Check if it should be made delayed
                if (caster.affected_by_delay_effect(match_data.current_turn)) and (
                    player_orders.delay_spell == caster.lh_id
                ):
                    cast_spell_lh.flags['delayed'] = True
                    caster.set_delayed_spell(match_data.current_turn, cast_spell_lh)
                    caster.effects[match_data.current_turn]['DelayEffect'] = 0
                    match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectDelaySpell', actor_id=caster.id)
                # Else add it to stack
                else:
                    self.add_spell_to_stack(cast_spell_lh)

            # Repeat the same process for spell(s) selected from other hands.
            if cast_spell_rh:
                cast_spell_rh.target_id = self.select_spell_target(
                    player_orders.order_target_rh,
                    cast_spell_rh.default_target,
                    player_orders.participant_id,
                    match_data,
                    search_alive_only=self.SPELL_TARGET_ALIVE_ONLY,
                )
                cast_spell_rh.caster_id = player_orders.participant_id
                cast_spell_rh.cast_turn = match_data.current_turn
                caster = match_data.require_participant(cast_spell_rh.caster_id)
                if (caster.affected_by_permanency(match_data.current_turn)) and (
                    player_orders.make_spell_permanent == caster.rh_id
                ):
                    # Only some spells can be made permanent; the attempt is used up either way
                    if cast_spell_rh.id in self.get_ids_spells_permanentable():
                        cast_spell_rh.duration = match_data.DATA_PERMANENT_DURATION
                    caster.effects[match_data.current_turn]['Permanency'] = 0
                    match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectPermanency', actor_id=caster.id)
                if (caster.affected_by_delay_effect(match_data.current_turn)) and (
                    player_orders.delay_spell == caster.rh_id
                ):
                    cast_spell_rh.flags['delayed'] = True
                    caster.set_delayed_spell(match_data.current_turn, cast_spell_rh)
                    caster.effects[match_data.current_turn]['DelayEffect'] = 0
                    match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectDelaySpell', actor_id=caster.id)
                else:
                    self.add_spell_to_stack(cast_spell_rh)

            # Repeat the same process for spell(s) selected from other hands.
            if cast_spell_bh:
                caster = match_data.require_participant(cast_spell_bh.caster_id)
                # For spells that end with BH, we assume that they are cast with LH and use orders from LH;
                # This simplifies conflicting situations like SWWC/WSSC, CW/CW with diff hand orders, etc.
                # This also pre-closes potential issues with BH monsters targeting, should they be introduced someday.
                cast_spell_bh.used_hand = Actor.PLAYER_LEFT_HAND_ID
                cast_spell_bh.target_id = self.select_spell_target(
                    player_orders.order_target_lh,
                    cast_spell_bh.default_target,
                    player_orders.participant_id,
                    match_data,
                    search_alive_only=self.SPELL_TARGET_ALIVE_ONLY,
                )
                if (caster.affected_by_permanency(match_data.current_turn)) and (
                    player_orders.make_spell_permanent == caster.rh_id
                    or player_orders.make_spell_permanent == caster.lh_id
                ):
                    # Only some spells can be made permanent; the attempt is used up either way
                    if cast_spell_bh.id in self.get_ids_spells_permanentable():
                        cast_spell_bh.duration = match_data.DATA_PERMANENT_DURATION
                    caster.effects[match_data.current_turn]['Permanency'] = 0
                    match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectPermanency', actor_id=caster.id)
                cast_spell_bh.caster_id = player_orders.participant_id
                cast_spell_bh.cast_turn = match_data.current_turn
                if (caster.affected_by_delay_effect(match_data.current_turn)) and (
                    player_orders.delay_spell == caster.lh_id or player_orders.delay_spell == caster.rh_id
                ):
                    cast_spell_bh.flags['delayed'] = True
                    caster.set_delayed_spell(match_data.current_turn, cast_spell_bh)
                    caster.effects[match_data.current_turn]['DelayEffect'] = 0
                    match_data.add_log_entry(match_data.LOG_SHIELDS, 'effectDelaySpell', actor_id=caster.id)
                else:
                    self.add_spell_to_stack(cast_spell_bh)

    def check_delayed_spell_cast(self, match_orders: 'DefaultOrders', match_data: 'DefaultMatchData') -> None:
        """Put delayed spell in queue.

        If participant had a delayed spell and gave respective orders.

        Arguments:
            match_orders (object): DefaultOrders instance, match orders
            match_data (object): DefaultMatchData instance, match data
        """
        for participant_id in match_data.get_ids_participants_active():
            player_orders = match_orders.search_orders(match_data.match_id, match_data.current_turn, participant_id)
            if player_orders is None:
                # raise Exception('No orders = no delayed spells')
                continue
            if player_orders.cast_delayed_spell:
                caster = match_data.require_participant(participant_id)
                delayed_spell = caster.get_delayed_spell(match_data.current_turn)
                if delayed_spell is not None:
                    # The target was set on the turn the spell was banked (a hand or a banked summon ID became
                    # the monster summoned with it, see check_delayed_spell_target). It is looked up as at selection:
                    # where the spellbook lets spells target the dead, a dead target stays (Raise Dead reaches it,
                    # other spells go to nobody in their precast checks); otherwise a dead target means nobody.
                    target = match_data.get_actor_by_id(
                        delayed_spell.target_id, search_alive_only=self.SPELL_TARGET_ALIVE_ONLY
                    )
                    if target is None:
                        delayed_spell.target_id = 0
                    self.add_spell_to_stack(delayed_spell)
                    caster.clear_delayed_spell(match_data.current_turn)

    def check_delayed_spell_target(self, match_data: 'DefaultMatchData') -> None:
        """Aim a spell banked this turn at a hand or a banked summon ID at the monster summoned with it.

        Delay Effect: a banked spell keeps the targets set when it was cast. A hand or a banked summon ID stands for
        the monster summoned with it this turn, so once this turn's spells are cast, the banked spell is aimed at that
        monster, or at nobody if none was summoned. When fired, it hits that monster if it is still there
        (see check_delayed_spell_cast). To be called after cast_spells.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
        """
        for participant_id in match_data.get_ids_participants_active():
            caster = match_data.require_participant(participant_id)
            delayed_spell = caster.get_delayed_spell(match_data.current_turn)
            if delayed_spell is not None:
                # Only a spell banked this turn: an older one got its target on the turn it was banked
                if delayed_spell.cast_turn == match_data.current_turn:
                    if delayed_spell.target_id in match_data.get_ids_hands(search_alive_only=False):
                        # A hand: the monster summoned with it this turn
                        monster = match_data.get_monster_by_turn_and_hand(
                            match_data.current_turn, delayed_spell.target_id
                        )
                        if monster is None:
                            delayed_spell.target_id = 0
                        else:
                            delayed_spell.target_id = monster.id
                    elif delayed_spell.target_id in match_data.get_ids_banked_summons(search_alive_only=False):
                        # A banked summon ID: the monster the participant's banked summon made this turn
                        monster = match_data.get_monster_by_turn_and_hand(
                            match_data.current_turn, delayed_spell.target_id
                        )
                        if monster is None:
                            delayed_spell.target_id = 0
                        else:
                            delayed_spell.target_id = monster.id

    def check_mindspells_clash(self, match_data: 'DefaultMatchData') -> None:
        """Check mind spells clashes.

        Mind spells (that alter gestures for the next turn) clash
        and fizzle (i.e. negate each other) if cast at the same target.
        When we attempt to cast a mind spell (for example with .cast_spell_fear())
        we increase .states['mindspells_this_turn'] counter for the mind spell target.
        After resolving those spells (f.e. calling .resolve_spell_fear()) we check
        for clashes here and remove effects for all actors that have a clash.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
        """
        for p in match_data.participant_list:
            if p.is_alive and p.states[match_data.current_turn]['mindspells_this_turn'] > 1:
                p.remove_mindspell_effects(match_data.current_turn)
                if (
                    match_data.is_current_turn_normal()
                    or p.states[match_data.current_turn]['mindspells_this_turn']
                    != p.states[match_data.current_turn - 1]['mindspells_this_turn']
                ):
                    # A permanent mind spell from an earlier turn survives the clash: nobody regains control
                    if p.affected_by_permanent_mindspell(match_data.current_turn):
                        pass
                    else:
                        match_data.add_log_entry(
                            match_data.LOG_ATTACK_AND_SPECIALS,
                            'effectMindSpellCancel',
                            actor_id=p.id,
                            target_id=p.id,
                            pronoun_owner_id=p.id,
                        )
        for m in match_data.monster_list:
            if m.is_alive and m.states[match_data.current_turn]['mindspells_this_turn'] > 1:
                m.remove_mindspell_effects(match_data.current_turn)
                # A permanent mind spell from an earlier turn survives the clash: nobody regains control
                if m.affected_by_permanent_mindspell(match_data.current_turn):
                    pass
                else:
                    match_data.add_log_entry(
                        match_data.LOG_ATTACK_AND_SPECIALS,
                        'effectMindSpellCancel',
                        actor_id=m.id,
                        target_id=m.id,
                        pronoun_owner_id=m.id,
                    )

    def check_elemental_spells_clash(self, match_data: 'DefaultMatchData') -> None:
        """Check elemental spells clashes.

        Elemental spells (storms and elementals) clash
        and fizzle (i.e. negate each other) if cast / present at the turn.
        When we attempt to cast an elemental spell, we increase
        .turn_info['fire_storms'] counter for the turn. Here we check all these
        counters and account for clashes before resolving those spells.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
        """
        if match_data.turns_info[match_data.current_turn]['elementals_clash']:
            match_data.add_log_entry(match_data.LOG_COUNTERS_AND_DEFLECTS, 'effectFireElementalIceElementalCancel')

        fire_elemental_ids = match_data.get_ids_monsters(monster_type=match_data.MONSTER_TYPE_FIREELEM)
        fire_elemental_exists = len(fire_elemental_ids)
        ice_elemental_ids = match_data.get_ids_monsters(monster_type=match_data.MONSTER_TYPE_ICEELEM)
        ice_elemental_exists = len(ice_elemental_ids)

        if (
            match_data.turns_info[match_data.current_turn]['fire_storms']
            and match_data.turns_info[match_data.current_turn]['ice_storms']
        ):
            # If both Firestorm(s) and Icestorm(s) were cast, fizzle storms
            for s in self.stack:
                if s.resolve and s.id in self.get_ids_spells_storms():
                    s.resolve = False
            match_data.turns_info[match_data.current_turn]['fire_storms'] = 0
            match_data.turns_info[match_data.current_turn]['ice_storms'] = 0
            match_data.add_log_entry(match_data.LOG_COUNTERS_AND_DEFLECTS, 'effectFireStormIceStormCancel')

        # there can be 0 or 1 elem of each type due to checks in resolve_spell_summon_monster()
        if fire_elemental_exists:
            if match_data.turns_info[match_data.current_turn]['fire_storms']:
                # If Firestorm(s) were cast and Fire Elemental present, absorb elem
                for e in fire_elemental_ids:
                    match_data.set_destroy_monster_now_by_id(e)
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS, 'effectElementalAbsorbedByStorm', actor_id=e
                )
            elif match_data.turns_info[match_data.current_turn]['ice_storms']:
                # If Icestorm(s) were cast and Fire Elemental present, fizzle storms and destroy elem
                for s in self.stack:
                    if s.resolve and s.id in self.get_ids_spells_ice_storm():
                        s.resolve = False
                match_data.turns_info[match_data.current_turn]['ice_storms'] = 0
                for e in fire_elemental_ids:
                    match_data.set_destroy_monster_now_by_id(e)
                match_data.add_log_entry(match_data.LOG_COUNTERS_AND_DEFLECTS, 'effectIceStormFireElementalCancel')

        # there can be 0 or 1 elem of each type due to checks in resolve_spell_summon_monster()
        if ice_elemental_exists:
            if match_data.turns_info[match_data.current_turn]['ice_storms']:
                # If Icestorm(s) were cast and Ice Elemental present, absorb elem
                for e in ice_elemental_ids:
                    match_data.set_destroy_monster_now_by_id(e)
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS, 'effectElementalAbsorbedByStorm', actor_id=e
                )
            elif match_data.turns_info[match_data.current_turn]['fire_storms']:
                # If Firestorm(s) were cast and Ice Elemental present, fizzle storms and destroy elem
                for s in self.stack:
                    if s.resolve and s.id in self.get_ids_spells_fire_storm():
                        s.resolve = False
                match_data.turns_info[match_data.current_turn]['fire_storms'] = 0
                for e in ice_elemental_ids:
                    match_data.set_destroy_monster_now_by_id(e)
                match_data.add_log_entry(match_data.LOG_COUNTERS_AND_DEFLECTS, 'effectFireStormIceElementalCancel')

    def check_raise_dead_finger_of_death_clash(self, match_data: 'DefaultMatchData') -> None:
        """Check Raise Dead and Finger of Death clashes.

        Raise Dead and Finger of Death at the same live target cancel each other.
        Raise Dead that lands on a live target marks it at cast (.states['risenfromdead']).
        Every Finger of Death at a marked target fizzles, and so does every Raise Dead at that target:
        the target neither dies nor is healed.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
        """
        for fod in self.stack:
            if fod.resolve and fod.id == self.get_id_spell_by_code('finger_of_death'):
                target = match_data.get_actor_by_id(fod.target_id)
                if target is not None and target.states[match_data.current_turn]['risenfromdead']:
                    fod.resolve = False
                    for rd in self.stack:
                        if rd.id == self.get_id_spell_by_code('raise_dead') and rd.target_id == target.id:
                            rd.resolve = False
                    match_data.add_log_entry(
                        match_data.LOG_COUNTERS_AND_DEFLECTS,
                        'castRaiseDeadFoD',
                        actor_id=fod.caster_id,
                        target_id=target.id,
                    )

    # SPELL CAST section

    """All spells are cast in two stage - 'cast' (or 'fired' or 'started') and 'resolve'.
    This is because some spells interact with others before taking effect
    (for example, Ice Storm and Fire Storm negate each other and produce a single message).
    This means we have to 'start' casting all spells, then take note of such collisions, then resolve all.

    However, this approach had to be modified due to the way targetting works (specifically we need
    to track effects on monsters that are not yet summoned - and might not be resolved -
    and were targeted by hand ID). To avoid having additional target list that would have to be
    mapped to existing targets later, we resolve Dispel Magic, CounterSpell, Magic Mirror and all Summons
    (i.e. spell with IDs 1..9) during cast phase, then do checks, then resolve everything else.
    It is not elegant, but it gets job done.

    Similar spells might use common functions:
    Goblins, Ogres, Troll and Giants use resolve_spell_summon_monster()
    Disease and Poison use resolve_spell_sickness()
    Mindspells use cast_spell_mind_spell
    Cause and Cure wounds spells use resolve_spell_cause_wounds() and resolve_spell_cure_wounds()

    All functions below that match patterns cast_spell_[spellcode] or resolve_spell_[spellcode]
    use the same Arguments:
        spell (object): Spell instance, spell that is being cast
        match_data (object): DefaultMatchData instance, match data
    """

    def cast_spell_dispel_magic(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, False)

        match_data.add_log_entry(match_data.LOG_SHIELDS, 'castDispelMagicResolved', actor_id=spell.caster_id)

        # Remove all non-DispelMagic spells from queue
        self.stack[:] = [s for s in self.stack if s.id in self.get_ids_spells_dispel_magic()]

        # Remove all effects from all participants
        for p in match_data.participant_list:
            if p.is_alive:
                p.remove_all_effects(match_data.current_turn)
                p.remove_all_effects(match_data.current_turn + 1)
                # No mind spell is left this turn, so nothing can clash
                # (the counter may come from the normal turn before a hasted one)
                p.states[match_data.current_turn]['mindspells_this_turn'] = 0
                # A Blindness / Invisibility held for the next normal turn is removed too
                p.states[match_data.current_turn]['blindness_held'] = 0
                p.states[match_data.current_turn]['invisibility_held'] = 0

        # Remove all effects from all monsters
        for m in match_data.monster_list:
            if m.is_alive:
                m.remove_all_effects(match_data.current_turn)
                m.remove_all_effects(match_data.current_turn + 1)

        # Shield target
        target = match_data.get_actor_by_id(spell.target_id)
        if target is not None:
            target.effects[match_data.current_turn]['PShield'] = 1
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castShieldResolved', actor_id=spell.caster_id, target_id=target.id
            )

        # Destroy all monsters EOT
        for m in match_data.monster_list:
            if m.is_alive:
                m.set_destroy_eot()

    def resolve_spell_dispel_magic(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_counter_spell(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, False)

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castCounterSpellNobody', actor_id=spell.caster_id)
        else:
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castCounterSpellResolved', actor_id=spell.caster_id, target_id=target.id
            )
            target.effects[match_data.current_turn]['PShield'] = 1
            target.effects[match_data.current_turn]['MShield'] = 1

    def resolve_spell_counter_spell(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_magic_mirror(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, False)

        target = match_data.get_actor_by_id(spell.target_id)

        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMagicMirrorNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS, 'castMagicMirrorCountered', actor_id=spell.caster_id
            )
        else:  # cast at target
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castMagicMirrorResolved', actor_id=spell.caster_id, target_id=target.id
            )
            target.effects[match_data.current_turn]['MagicMirror'] = 1

    def resolve_spell_magic_mirror(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_raise_dead(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True, search_alive_only=False)

        target = match_data.get_actor_by_id(spell.target_id, search_alive_only=False)

        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castRaiseDeadNobody', actor_id=spell.caster_id)
        elif target.turn_surrendered > -1:
            match_data.add_log_entry(
                match_data.LOG_TARGET_NOBODY,
                'castRaiseDeadSurrendered',
                actor_id=spell.caster_id,
                target_id=target.id,
                pronoun_owner_id=target.id,
            )
        elif target.is_alive and target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS, 'castRaiseDeadCountered', actor_id=spell.caster_id
            )
        elif target.is_alive:
            # Raise Dead at a live target heals 5 HP like a Cure (in resolve_spell_raise_dead) and nothing else.
            # The mark lets a Finger of Death at the same target cancel with it
            # (check_raise_dead_finger_of_death_clash).
            target.states[match_data.current_turn]['risenfromdead'] = spell.caster_id
        else:
            if isinstance(target, DefaultMonster):
                target.is_alive = True
                target.turn_destroyed = -1
                target.destroy_eot = False
                target.hp = target.starting_hp
                target.destroy_before_attack = False
                target.controller_id = spell.caster_id
                target.init_effects_and_states(match_data.current_turn)
                target.init_effects_and_states(match_data.current_turn + 1)
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS,
                    'castRaiseDeadActorRisen',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )
            else:
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS, 'castRaiseDeadResolved', actor_id=spell.caster_id, target_id=target.id
                )
                target.states[match_data.current_turn]['risenfromdead'] = spell.caster_id

    def resolve_spell_raise_dead(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        # A dead target is revived at cast (a monster) or in the clean-up phase (a participant);
        # only Raise Dead at a live target (marked at cast) is resolved here
        target = match_data.get_actor_by_id(spell.target_id)
        if target is not None and target.states[match_data.current_turn]['risenfromdead']:
            target.increase_hp(5)
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castRaiseDeadAtAliveActor', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_summon_goblin(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

        target = match_data.get_actor_by_id(spell.target_id)
        # A monster cast at a hand or a banked summon ID is the same as a monster cast at nobody, even if that hand or
        # banked summon made another monster this turn
        if target is None or (isinstance(target, DefaultMonster) and target.turn_created == match_data.current_turn):
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castSummonMonsterNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castSummonMonsterCountered',
                actor_id=spell.caster_id,
                spell_id=spell.id,
            )
        else:
            monster_type = match_data.MONSTER_TYPE_GOBLIN
            self.resolve_spell_summon_monster(spell, monster_type, match_data)

    def resolve_spell_summon_goblin(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_summon_ogre(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

        target = match_data.get_actor_by_id(spell.target_id)
        # A monster cast at a hand or a banked summon ID is the same as a monster cast at nobody, even if that hand or
        # banked summon made another monster this turn
        if target is None or (isinstance(target, DefaultMonster) and target.turn_created == match_data.current_turn):
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castSummonMonsterNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castSummonMonsterCountered',
                actor_id=spell.caster_id,
                spell_id=spell.id,
            )
        else:
            monster_type = match_data.MONSTER_TYPE_OGRE
            self.resolve_spell_summon_monster(spell, monster_type, match_data)

    def resolve_spell_summon_ogre(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_summon_troll(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

        target = match_data.get_actor_by_id(spell.target_id)
        # A monster cast at a hand or a banked summon ID is the same as a monster cast at nobody, even if that hand or
        # banked summon made another monster this turn
        if target is None or (isinstance(target, DefaultMonster) and target.turn_created == match_data.current_turn):
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castSummonMonsterNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castSummonMonsterCountered',
                actor_id=spell.caster_id,
                spell_id=spell.id,
            )
        else:
            monster_type = match_data.MONSTER_TYPE_TROLL
            self.resolve_spell_summon_monster(spell, monster_type, match_data)

    def resolve_spell_summon_troll(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_summon_giant(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

        target = match_data.get_actor_by_id(spell.target_id)
        # A monster cast at a hand or a banked summon ID is the same as a monster cast at nobody, even if that hand or
        # banked summon made another monster this turn
        if target is None or (isinstance(target, DefaultMonster) and target.turn_created == match_data.current_turn):
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castSummonMonsterNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castSummonMonsterCountered',
                actor_id=spell.caster_id,
                spell_id=spell.id,
            )
        else:
            monster_type = match_data.MONSTER_TYPE_GIANT
            self.resolve_spell_summon_monster(spell, monster_type, match_data)

    def resolve_spell_summon_giant(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_summon_fire_elemental(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, False, False, False)

        monster_type = match_data.MONSTER_TYPE_FIREELEM
        self.resolve_spell_summon_monster(spell, monster_type, match_data)

    def resolve_spell_summon_fire_elemental(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def cast_spell_summon_ice_elemental(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, False, False, False)

        monster_type = match_data.MONSTER_TYPE_ICEELEM
        self.resolve_spell_summon_monster(spell, monster_type, match_data)

    def resolve_spell_summon_ice_elemental(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        return

    def resolve_spell_summon_monster(self, spell: Spell, monster_type: int, match_data: 'DefaultMatchData') -> None:
        """Template monster summon function.

        Called by specific monster summon functions.

        Arguments:
            spell (object): Spell instance, spell that is being cast
            monster_type (int): monster type
            match_data (object): DefaultMatchData instance, match data
        """
        # Get random pronouns and create a temporary monster.
        # Provide seed to select pronouns. A banked summon keeps the turn it was cast on in the seed,
        # so replayed matches keep its monster's pronouns.
        gender = match_data.get_rng(
            'gender', match_data.match_id, spell.cast_turn, spell.caster_id, spell.used_hand
        ).choice([0, 1, 2])
        # Delay Effect: a fired banked summon makes its monster this turn, at the summoner's banked summon ID,
        # not at the hand that cast it (that hand may summon again this turn)
        if spell.flags['delayed']:
            summoner_hand_id = spell.caster_id * match_data.DATA_HAND_ID_OFFSET + Actor.PLAYER_BANKED_SUMMON_ID
            summon_turn = match_data.current_turn
        else:
            summoner_hand_id = spell.caster_id * match_data.DATA_HAND_ID_OFFSET + spell.used_hand
            summon_turn = spell.cast_turn
        new_monster = match_data.create_monster(
            spell.caster_id,
            monster_type,
            spell.caster_id,
            summoner_hand_id,
            summon_turn,
            gender,
        )

        # For Goblins, Ogres, Trolls, Giants
        if monster_type in [
            match_data.MONSTER_TYPE_GOBLIN,
            match_data.MONSTER_TYPE_OGRE,
            match_data.MONSTER_TYPE_TROLL,
            match_data.MONSTER_TYPE_GIANT,
        ]:
            target = match_data.require_actor(spell.target_id)
            # (we have previously verified that target is not None is cast_spell_summon_*)
            # Determine monster controller - if monster is summoned
            # at another monster, they share controller
            if isinstance(target, DefaultParticipant):
                new_monster.controller_id = target.id
            elif isinstance(target, DefaultMonster):
                new_monster.controller_id = target.controller_id
            controller = match_data.get_participant_by_id(new_monster.controller_id)
            if controller is not None:
                controller_id = controller.id
            else:
                controller_id = 0
            monster_id = match_data.get_next_monster_id()
            # Get new ID
            new_monster.set_actor_id(monster_id)
            if controller_id:
                # Get a random attack target (might be overridden with orders later)
                new_monster.attack_id = match_data.get_random_opponent_id(controller_id)
            else:
                new_monster.attack_id = 0
            # Add monster to the list and log the event
            match_data.monster_list.append(new_monster)
            match_data.add_log_entry(
                match_data.LOG_SUMMON_BASIC,
                'castSummonMonsterResolved',
                actor_id=spell.caster_id,
                target_id=controller_id,
                attack_id=new_monster.id,
            )

        # For Fire and Ice elementals
        elif monster_type in [match_data.MONSTER_TYPE_FIREELEM, match_data.MONSTER_TYPE_ICEELEM]:
            # elems are not controlled by the caster
            new_monster.controller_id = 0
            # Check for other elems present on the field.
            fire_elemental_ids = match_data.get_ids_monsters(monster_type=match_data.MONSTER_TYPE_FIREELEM)
            fire_elemental_exists = len(fire_elemental_ids)
            ice_elemental_ids = match_data.get_ids_monsters(monster_type=match_data.MONSTER_TYPE_ICEELEM)
            ice_elemental_exists = len(ice_elemental_ids)
            # Remove previous elem of the same type right now
            if (
                monster_type == match_data.MONSTER_TYPE_FIREELEM and fire_elemental_exists
            ):  # there are previous fire elems
                for e in fire_elemental_ids:
                    elem = match_data.require_monster(e)
                    elem.destroy_now()
            if monster_type == match_data.MONSTER_TYPE_ICEELEM and ice_elemental_exists:  # there are previous ice elems
                for e in ice_elemental_ids:
                    elem = match_data.require_monster(e)
                    elem.destroy_now()

            # Request and set ID
            monster_id = match_data.get_next_monster_id()
            new_monster.set_actor_id(monster_id)
            # Add monster to the list and log the event
            match_data.monster_list.append(new_monster)
            if monster_type == match_data.MONSTER_TYPE_FIREELEM:
                match_data.add_log_entry(
                    match_data.LOG_SUMMON_ELEM, 'castFireElementalResolved2', actor_id=spell.caster_id
                )
                if fire_elemental_exists:  # there are previous fire elems
                    match_data.add_log_entry(
                        match_data.LOG_ATTACK_AND_SPECIALS, 'effectFireElementalsMerge', actor_id=spell.caster_id
                    )
            elif monster_type == match_data.MONSTER_TYPE_ICEELEM:
                match_data.add_log_entry(
                    match_data.LOG_SUMMON_ELEM, 'castIceElementalResolved2', actor_id=spell.caster_id
                )
                if ice_elemental_exists:  # there are previous ice elems
                    match_data.add_log_entry(
                        match_data.LOG_ATTACK_AND_SPECIALS, 'effectIceElementalsMerge', actor_id=spell.caster_id
                    )

            # If both types of elems present, mark them for death before attacks
            # We do not kill them now because other elems might resolve later, and they need to merge
            fire_elemental_ids = match_data.get_ids_monsters(monster_type=match_data.MONSTER_TYPE_FIREELEM)
            fire_elemental_exists = len(fire_elemental_ids)
            ice_elemental_ids = match_data.get_ids_monsters(monster_type=match_data.MONSTER_TYPE_ICEELEM)
            ice_elemental_exists = len(ice_elemental_ids)

            if fire_elemental_exists and ice_elemental_exists:
                for e in fire_elemental_ids:
                    match_data.set_destroy_monster_before_attack_by_id(e)
                for e in ice_elemental_ids:
                    match_data.set_destroy_monster_before_attack_by_id(e)
                match_data.turns_info[match_data.current_turn]['elementals_clash'] = 1

    def cast_spell_haste(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_haste(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)

        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castHasteNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castHasteCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.type == Actor.ACTOR_TYPE_MONSTER:
            if target.effects[match_data.current_turn]['Haste'] < match_data.DATA_PERMANENT_DURATION:
                target.effects[match_data.current_turn]['Haste'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS, 'castHasteResolved', actor_id=spell.caster_id, target_id=target.id
                )
        else:
            if (
                target.effects[match_data.current_turn]['Haste'] < match_data.DATA_PERMANENT_DURATION
                and target.effects[match_data.current_turn + 1]['Haste'] < match_data.DATA_PERMANENT_DURATION
            ):
                target.effects[match_data.current_turn + 1]['Haste'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS, 'castHasteResolved', actor_id=spell.caster_id, target_id=target.id
                )

    def cast_spell_time_stop(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_time_stop(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)

        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castTimeStopNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castTimeStopCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                target.effects[match_data.current_turn + 1]['TimeStop'] = 1
            else:
                target.effects[match_data.current_turn]['TimeStop'] = 1
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castTimeStopResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_protection(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_protection(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)

        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castProtectionNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castProtectionCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if target.effects[match_data.current_turn]['Protection'] < match_data.DATA_PERMANENT_DURATION:
                target.effects[match_data.current_turn]['Protection'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS, 'castProtectionResolved', actor_id=spell.caster_id, target_id=target.id
                )

    def cast_spell_resist_heat(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_resist_heat(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castResistHeatNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castResistHeatCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif isinstance(target, DefaultMonster) and target.monster_type == match_data.MONSTER_TYPE_FIREELEM:
            match_data.set_destroy_monster_before_attack_by_id(spell.target_id)
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS, 'castResistHeatDestroysFireElemental', actor_id=spell.caster_id
            )
        else:
            target.effects[match_data.current_turn]['ResistHeat'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castResistHeatResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_resist_cold(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_resist_cold(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castResistColdNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castResistColdCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif isinstance(target, DefaultMonster) and target.monster_type == match_data.MONSTER_TYPE_ICEELEM:
            match_data.set_destroy_monster_before_attack_by_id(spell.target_id)
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS, 'castResistColdDestroysIceElemental', actor_id=spell.caster_id
            )
        else:
            target.effects[match_data.current_turn]['ResistCold'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castResistColdResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_mind_spell(self, spell: Spell, match_data: 'DefaultMatchData') -> None:
        """First cast phase for all mind spells.

        Mind spells:
        Paralysis, Fear, Confusion, Amnesia, Charm Monster, Charm Person

        Arguments:
            spell (object): Spell instance, spell that is being cast
            match_data (object): DefaultMatchData instance, match data
        """
        self.make_precast_target_checks(spell, match_data, True, True, True)
        target = match_data.get_actor_by_id(spell.target_id)
        if target is not None and spell.resolve is True and not target.affected_by_mshield(match_data.current_turn):
            target.states[match_data.current_turn]['mindspells_this_turn'] += 1

    def cast_spell_paralysis(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_paralysis(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMindSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMindSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.affected_by_permanent_mindspell(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS,
                'castMindSpellOverridenByPermanent',
                actor_id=spell.caster_id,
                target_id=target.id,
                spell_id=spell.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                target.effects[match_data.current_turn + 1]['Paralysis'] = spell.duration
                target.states[match_data.current_turn + 1]['paralyzed_by_id'] = spell.orders_by_id
            else:
                target.effects[match_data.current_turn]['Paralysis'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_MINDSPELLS, 'castParalysisResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_amnesia(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_amnesia(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMindSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMindSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.affected_by_permanent_mindspell(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS,
                'castMindSpellOverridenByPermanent',
                actor_id=spell.caster_id,
                target_id=target.id,
                spell_id=spell.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                target.effects[match_data.current_turn + 1]['Amnesia'] = spell.duration
            else:
                target.effects[match_data.current_turn]['Amnesia'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_MINDSPELLS, 'castAmnesiaResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_fear(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_fear(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMindSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMindSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.affected_by_permanent_mindspell(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS,
                'castMindSpellOverridenByPermanent',
                actor_id=spell.caster_id,
                target_id=target.id,
                spell_id=spell.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                target.effects[match_data.current_turn + 1]['Fear'] = spell.duration
            else:
                target.effects[match_data.current_turn]['Fear'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_MINDSPELLS, 'castFearResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_confusion(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_confusion(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMindSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMindSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.affected_by_permanent_mindspell(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS,
                'castMindSpellOverridenByPermanent',
                actor_id=spell.caster_id,
                target_id=target.id,
                spell_id=spell.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                target.effects[match_data.current_turn + 1]['Confusion'] = spell.duration
            else:
                target.effects[match_data.current_turn]['Confusion'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_MINDSPELLS, 'castConfusionResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_charm_monster(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_charm_monster(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMindSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMindSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.affected_by_permanent_mindspell(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS,
                'castMindSpellOverridenByPermanent',
                actor_id=spell.caster_id,
                target_id=target.id,
                spell_id=spell.id,
            )
        else:
            if isinstance(target, DefaultParticipant):
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS,
                    'castCharmMonsterWrongTargetType',
                    actor_id=spell.orders_by_id,
                    target_id=target.id,
                    pronoun_owner_id=target.id,
                )
            # Most mindspell effects get cleared during check_mindspells_clash(),
            # but changing controller survives that, so we add this guard here.
            elif target.states[match_data.current_turn]['mindspells_this_turn'] > 1:
                pass
            # RB allows charming elems, but it has no real effect
            # (except for the weird like Ice Elemental looks, glassy-eyed, at caster).
            # Meanwhile, elems having no controllers is useful in other places.
            elif target.monster_type in [
                match_data.MONSTER_TYPE_GOBLIN,
                match_data.MONSTER_TYPE_OGRE,
                match_data.MONSTER_TYPE_TROLL,
                match_data.MONSTER_TYPE_GIANT,
            ]:
                target.controller_id = spell.orders_by_id
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS,
                    'castCharmMonsterResolved',
                    actor_id=spell.orders_by_id,
                    target_id=target.id,
                )
            else:
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS,
                    'castCharmMonsterElemental',
                    actor_id=spell.orders_by_id,
                    target_id=target.id,
                )

    def cast_spell_charm_person(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_charm_person(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMindSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castMindSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        elif target.affected_by_permanent_mindspell(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_ATTACK_AND_SPECIALS,
                'castMindSpellOverridenByPermanent',
                actor_id=spell.caster_id,
                target_id=target.id,
                spell_id=spell.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_MONSTER:
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS,
                    'castCharmPersonWrongTargetType',
                    actor_id=spell.orders_by_id,
                    target_id=target.id,
                )
            else:
                target.effects[match_data.current_turn + 1]['CharmPerson'] = spell.duration
                target.states[match_data.current_turn + 1]['charmed_by_id'] = spell.orders_by_id
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS,
                    'castCharmPersonResolved',
                    actor_id=spell.orders_by_id,
                    target_id=target.id,
                )

    def resolve_spell_sickness(self, spell: Spell, match_data: 'DefaultMatchData', sickness_type: str) -> None:
        """Resolve Disease and Poison.

        Arguments:
            spell (object): Spell instance, spell that is being cast
            match_data (object): DefaultMatchData instance, match data
            sickness_type (string): 'Disease' or 'Poison'
        """
        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castSicknessNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castSicknessCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_MONSTER:
                match_data.set_destroy_actor_eot_by_id(spell.target_id)
                target.effects[match_data.current_turn][sickness_type] = 1
                match_data.add_log_entry(
                    match_data.LOG_DAMAGE_AND_POISON, 'effectSickness1', actor_id=spell.caster_id, target_id=target.id
                )
            else:
                # Contracted at once; the countdown counts this round plus the duration (the round-end tick starts it),
                # so same-turn cures find it. A re-cast while the countdown runs has no effect: the earlier death
                # stands.
                if target.effects[match_data.current_turn][sickness_type] == 0:
                    target.effects[match_data.current_turn][sickness_type] = spell.duration + 1
                match_data.add_log_entry(
                    match_data.LOG_DAMAGE_AND_POISON,
                    'castSicknessResolved',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_disease(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_disease(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        sickness_type = 'Disease'
        self.resolve_spell_sickness(spell, match_data, sickness_type)

    def cast_spell_poison(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_poison(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        sickness_type = 'Poison'
        self.resolve_spell_sickness(spell, match_data, sickness_type)

    def resolve_spell_cure_wounds(self, spell: Spell, match_data: 'DefaultMatchData', heal_amount: int) -> None:
        """Resolve cure wounds.

        Arguments:
            spell (object): Spell instance, spell that is being cast
            match_data (object): DefaultMatchData instance, match data
            heal_amount (int): Amount of HP healed
        """
        target = match_data.get_actor_by_id(spell.target_id)

        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castCureWoundsNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castCureWoundsCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            target.increase_hp(heal_amount)
            if heal_amount == 2:
                target.effects[match_data.current_turn]['Disease'] = 0
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castCureWoundsResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_cure_light_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_cure_light_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        heal_amount = 1
        self.resolve_spell_cure_wounds(spell, match_data, heal_amount)

    def cast_spell_cure_heavy_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_cure_heavy_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        heal_amount = 2
        self.resolve_spell_cure_wounds(spell, match_data, heal_amount)

    def cast_spell_antispell(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_antispell(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castAntiSpellNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castAntiSpellCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                target.states[match_data.current_turn]['antispelled'] = 1
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS, 'castAntiSpellResolved', actor_id=spell.caster_id, target_id=target.id
                )

    def cast_spell_blindness(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_blindness(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castBlindnessNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castBlindnessCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if (
                target.type == Actor.ACTOR_TYPE_PLAYER
                and target.effects[match_data.current_turn]['Blindness'] < match_data.DATA_PERMANENT_DURATION
                and target.effects[match_data.current_turn + 1]['Blindness'] < match_data.DATA_PERMANENT_DURATION
            ):
                target.effects[match_data.current_turn + 1]['Blindness'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS, 'castBlindnessResolved', actor_id=spell.caster_id, target_id=target.id
                )
            elif target.type == Actor.ACTOR_TYPE_MONSTER:
                match_data.set_destroy_monster_before_attack_by_id(spell.target_id)
                match_data.add_log_entry(
                    match_data.LOG_ACTOR_DEATH,
                    'castBlindnessResolvedMonster',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_invisibility(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_invisibility(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castInvisibilityNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castInvisibilityCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if (
                target.type == Actor.ACTOR_TYPE_PLAYER
                and target.effects[match_data.current_turn]['Invisibility'] < match_data.DATA_PERMANENT_DURATION
                and target.effects[match_data.current_turn + 1]['Invisibility'] < match_data.DATA_PERMANENT_DURATION
            ):
                target.effects[match_data.current_turn + 1]['Invisibility'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS, 'castInvisibilityResolved', actor_id=spell.caster_id, target_id=target.id
                )
            elif target.type == Actor.ACTOR_TYPE_MONSTER:
                match_data.set_destroy_monster_before_attack_by_id(spell.target_id)
                match_data.add_log_entry(
                    match_data.LOG_ACTOR_DEATH,
                    'castInvisibilityResolvedMonster',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_permanency(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_permanency(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(
                match_data.LOG_TARGET_NOBODY, 'castPermanencyAndDelayNobody', actor_id=spell.caster_id
            )
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castPermanencyAndDelayCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if (
                target.type == Actor.ACTOR_TYPE_PLAYER
                and target.effects[match_data.current_turn]['Permanency'] < match_data.DATA_PERMANENT_DURATION
                and target.effects[match_data.current_turn + 1]['Permanency'] < match_data.DATA_PERMANENT_DURATION
            ):
                target.effects[match_data.current_turn + 1]['Permanency'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS,
                    'castPermanencyAndDelayResolved',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_delay_effect(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_delay_effect(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(
                match_data.LOG_TARGET_NOBODY, 'castPermanencyAndDelayNobody', actor_id=spell.caster_id
            )
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castPermanencyAndDelayCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if (
                target.type == Actor.ACTOR_TYPE_PLAYER
                and target.effects[match_data.current_turn]['DelayEffect'] < match_data.DATA_PERMANENT_DURATION
                and target.effects[match_data.current_turn + 1]['DelayEffect'] < match_data.DATA_PERMANENT_DURATION
            ):
                target.effects[match_data.current_turn + 1]['DelayEffect'] = spell.duration
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS,
                    'castPermanencyAndDelayResolved',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_remove_enchantment(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_remove_enchantment(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(
                match_data.LOG_TARGET_NOBODY, 'castRemoveEnchantmentNobody', actor_id=spell.caster_id
            )
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castRemoveEnchantmentCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            target.remove_enchantments(match_data.current_turn)
            if target.type == Actor.ACTOR_TYPE_PLAYER:
                match_data.add_log_entry(
                    match_data.LOG_MINDSPELLS,
                    'castRemoveEnchantmentResolved',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )
                # A Blindness / Invisibility held for the next normal turn is removed too
                target.states[match_data.current_turn]['blindness_held'] = 0
                target.states[match_data.current_turn]['invisibility_held'] = 0
            elif target.type == Actor.ACTOR_TYPE_MONSTER:
                match_data.set_destroy_actor_eot_by_id(spell.target_id)
                match_data.add_log_entry(
                    match_data.LOG_ACTOR_DEATH,
                    'castRemoveEnchantmentResolvedMonster',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_shield(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_shield(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castShieldNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS, 'castShieldCountered', actor_id=spell.caster_id
            )
        else:
            target.effects[match_data.current_turn]['PShield'] = 1
            match_data.add_log_entry(
                match_data.LOG_SHIELDS, 'castShieldResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_magic_missile(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_magic_missile(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        # ignore protection during timestopped turns, but still check shields
        check_pshield = True
        check_protection = not match_data.is_current_turn_timestopped()

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castMagicMissileNobody', actor_id=spell.caster_id)
        elif target.affected_by_pshield(match_data.current_turn, check_pshield, check_protection):
            match_data.add_log_entry(
                match_data.LOG_DAMAGE_AND_POISON,
                'castMagicMissileCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            target.decrease_hp(1)
            match_data.add_log_entry(
                match_data.LOG_DAMAGE_AND_POISON,
                'castMagicMissileResolved',
                actor_id=spell.caster_id,
                target_id=target.id,
            )

    def resolve_spell_cause_wounds(self, spell: Spell, match_data: 'DefaultMatchData', damage_amount: int) -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castCauseWoundsNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castCauseWoundsCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            target.decrease_hp(damage_amount)
            match_data.add_log_entry(
                match_data.LOG_DAMAGE_AND_POISON,
                'castCauseWoundsResolved',
                actor_id=spell.caster_id,
                target_id=target.id,
            )

    def cast_spell_cause_light_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_cause_light_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        damage_amount = 2
        self.resolve_spell_cause_wounds(spell, match_data, damage_amount)

    def cast_spell_cause_heavy_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_cause_heavy_wounds(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        damage_amount = 3
        self.resolve_spell_cause_wounds(spell, match_data, damage_amount)

    def cast_spell_fireball(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_fireball(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castFireballNobody', actor_id=spell.caster_id)
        elif target.affected_by_mshield(match_data.current_turn):
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS,
                'castFireballCountered',
                actor_id=spell.caster_id,
                target_id=target.id,
            )
        else:
            if isinstance(target, DefaultMonster) and target.monster_type == match_data.MONSTER_TYPE_ICEELEM:
                match_data.set_destroy_monster_before_attack_by_id(spell.target_id)
                match_data.add_log_entry(
                    match_data.LOG_ACTOR_DEATH, 'castFireballIceElemental', actor_id=spell.caster_id
                )
            elif match_data.turns_info[match_data.current_turn]['ice_storms']:
                # will be handled during Ice Storm resolution
                target.states[match_data.current_turn]['fireballed'] = 1
            elif (not match_data.is_current_turn_timestopped()) and target.affected_by_resist_heat_permanent(
                match_data.current_turn
            ):
                match_data.add_log_entry(
                    match_data.LOG_SHIELDS,
                    'castFireballResistHeat',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                    pronoun_owner_id=target.id,
                )
            else:
                target.decrease_hp(5)
                match_data.add_log_entry(
                    match_data.LOG_DAMAGE_AND_POISON,
                    'castFireballResolved',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                    pronoun_owner_id=target.id,
                )

    def cast_spell_lightning_bolt(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_lightning_bolt(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        caster = match_data.require_actor(spell.caster_id)
        if spell.used_pattern['notation'] == 'WDDc' and caster.states[match_data.current_turn]['clap_of_lightning'] > 0:
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS, 'castClapOfLightningFizzle', actor_id=spell.caster_id
            )
        else:
            if spell.used_pattern['notation'] == 'WDDc':
                caster.states[match_data.current_turn]['clap_of_lightning'] += 1
            target = match_data.get_actor_by_id(spell.target_id)
            if target is None:
                match_data.add_log_entry(
                    match_data.LOG_TARGET_NOBODY, 'castLightningBoltNobody', actor_id=spell.caster_id
                )
            elif target.affected_by_mshield(match_data.current_turn):
                match_data.add_log_entry(
                    match_data.LOG_COUNTERS_AND_DEFLECTS,
                    'castLightningBoltCountered',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )
            else:
                target.decrease_hp(5)
                match_data.add_log_entry(
                    match_data.LOG_DAMAGE_AND_POISON,
                    'castLightningBoltResolved',
                    actor_id=spell.caster_id,
                    target_id=target.id,
                )

    def cast_spell_finger_of_death(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_finger_of_death(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castFingerOfDeathNobody', actor_id=spell.caster_id)
        else:
            match_data.set_destroy_actor_eot_by_id(spell.target_id)
            match_data.add_log_entry(
                match_data.LOG_DAMAGE_AND_POISON,
                'castFingerOfDeathResolved',
                actor_id=spell.caster_id,
                target_id=target.id,
            )

    def cast_spell_fire_storm(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, False, False, False)
        match_data.turns_info[match_data.current_turn]['fire_storms'] += 1

    def resolve_spell_fire_storm(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        # target = match_data.get_actor_by_id(spell.target_id)
        match_data.add_log_entry(match_data.LOG_DAMAGE_AND_POISON, 'castFireStormResolved', actor_id=spell.caster_id)
        for p in match_data.participant_list:
            if p.is_alive:
                if (not match_data.is_current_turn_timestopped()) and p.affected_by_resist_heat_permanent(
                    match_data.current_turn
                ):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectFireStormResistHeat',
                        actor_id=spell.caster_id,
                        attack_id=p.id,
                    )
                elif p.affected_by_mshield(match_data.current_turn):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectStormProtectedByMShield',
                        actor_id=spell.caster_id,
                        target_id=p.id,
                    )
                else:
                    p.decrease_hp(5)
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectFireStormDamaged',
                        actor_id=spell.caster_id,
                        target_id=p.id,
                    )
        for m in match_data.monster_list:
            if m.is_alive:
                if (not match_data.is_current_turn_timestopped()) and m.affected_by_resist_heat_permanent(
                    match_data.current_turn
                ):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectFireStormResistHeat',
                        actor_id=spell.caster_id,
                        attack_id=m.id,
                    )
                elif m.affected_by_mshield(match_data.current_turn):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectStormProtectedByMShield',
                        actor_id=spell.caster_id,
                        target_id=m.id,
                    )
                else:
                    m.decrease_hp(5)
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectFireStormDamaged',
                        actor_id=spell.caster_id,
                        target_id=m.id,
                    )

    def cast_spell_ice_storm(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, False, False, False)
        match_data.turns_info[match_data.current_turn]['ice_storms'] += 1

    def resolve_spell_ice_storm(self, spell: Spell, match_data: 'DefaultMatchData') -> None:

        # target = match_data.get_actor_by_id(spell.target_id)
        match_data.add_log_entry(match_data.LOG_DAMAGE_AND_POISON, 'castIceStormResolved', actor_id=spell.caster_id)
        for p in match_data.participant_list:
            if p.is_alive:
                if (not match_data.is_current_turn_timestopped()) and p.affected_by_resist_cold_permanent(
                    match_data.current_turn
                ):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectIceStormResistCold',
                        actor_id=spell.caster_id,
                        attack_id=p.id,
                    )
                elif p.affected_by_mshield(match_data.current_turn):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectStormProtectedByMShield',
                        actor_id=spell.caster_id,
                        target_id=p.id,
                    )
                elif p.states[match_data.current_turn]['fireballed']:
                    match_data.add_log_entry(
                        match_data.LOG_SHIELDS, 'castFireballIceStorm', actor_id=spell.caster_id, target_id=p.id
                    )
                else:
                    p.decrease_hp(5)
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectIceStormDamaged',
                        actor_id=spell.caster_id,
                        target_id=p.id,
                    )
        for m in match_data.monster_list:
            if m.is_alive:
                if (not match_data.is_current_turn_timestopped()) and m.affected_by_resist_cold_permanent(
                    match_data.current_turn
                ):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectIceStormResistCold',
                        actor_id=spell.caster_id,
                        attack_id=m.id,
                    )
                elif m.affected_by_mshield(match_data.current_turn):
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectStormProtectedByMShield',
                        actor_id=spell.caster_id,
                        target_id=m.id,
                    )
                elif m.states[match_data.current_turn]['fireballed']:
                    match_data.add_log_entry(
                        match_data.LOG_SHIELDS, 'castFireballIceStorm', actor_id=spell.caster_id, target_id=m.id
                    )
                else:
                    m.decrease_hp(5)
                    match_data.add_log_entry(
                        match_data.LOG_DAMAGE_AND_POISON,
                        'effectIceStormDamaged',
                        actor_id=spell.caster_id,
                        target_id=m.id,
                    )
