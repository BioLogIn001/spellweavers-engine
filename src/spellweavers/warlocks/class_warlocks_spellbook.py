from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from spellweavers.default.class_default_matchdata import DefaultMatchData
    from spellweavers.default.class_default_orders import DefaultOrders
    from spellweavers.warlocks.class_warlocks_matchdata import WarlocksMatchData

from spellweavers.core.class_actor import Actor
from spellweavers.core.class_spellbook import Spell, SpellDefinition
from spellweavers.default.class_default_actor import DefaultParticipant
from spellweavers.default.class_default_spellbook import DefaultSpellBook
from spellweavers.warlocks.class_warlocks_actor import WarlocksParticipant


class WarlocksSpellBook(DefaultSpellBook):
    """Thin Warlocks wrapper over Default SpellBook."""

    # For Warlocks, no spell can target the dead (no Raise Dead in spellbook)
    SPELL_TARGET_ALIVE_ONLY = True

    def __init__(self) -> None:
        """Overrides DefaultSpellBook.__init__:
        Title/code;
        ParaFC table (gesture_dict_paralysis, F->C, C->C) instead of ParaFF;
        Init spellbook."""
        super().__init__()

        self.title = "Ravenblack's Warlocks (ParaFC Maladroit)"
        self.spellbook_code = 'Warlocks'

        self.gesture_dict_paralysis = {'C': 'C', 'D': 'D', 'F': 'C', 'P': 'P', 'S': 'D', 'W': 'P', '>': '>'}

    def get_spell_definitions(self) -> list[SpellDefinition]:
        """Overrides DefaultSpellBook.get_spell_definitions: Warlocks spell table
        Spell table: Maladroitness (18) instead of Confusion,
        Clap of Lightning as its own spell (37; default: second Lightning Bolt pattern),
        no Raise Dead (41), Fire Elemental has its own pattern cWSSW (Bartle: one Summon Elemental cSWWS, target
        chooses),
        extra patterns Time Stop SPPFD and Blindness DFWFd, Antispell SPFP (Bartle SPF),
        priorities without Raise Dead.
        Return this spellbook's spell table (a fresh list on every call)."""
        # fmt: off
        return [
            {'id': 1, 'priority': 1, 'patterns': ["cDPW"], 'default_target': 'self', 'duration': 1,
                'code': 'dispel_magic', 'tags': []},
            {'id': 2, 'priority': 2, 'patterns': ["WPP", "WWS"], 'default_target': 'self', 'duration': 1,
                'code': 'counter_spell', 'tags': []},
            {'id': 3, 'priority': 3, 'patterns': ["cw"], 'default_target': 'self', 'duration': 1,
                'code': 'magic_mirror', 'tags': []},
            {'id': 4, 'priority': 4, 'patterns': ["SFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_goblin', 'tags': ["summon", ]},
            {'id': 5, 'priority': 5, 'patterns': ["PSFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_ogre', 'tags': ["summon", ]},
            {'id': 6, 'priority': 6, 'patterns': ["FPSFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_troll', 'tags': ["summon", ]},
            {'id': 7, 'priority': 7, 'patterns': ["WFPSFW"], 'default_target': 'self', 'duration': 1,
                'code': 'summon_giant', 'tags': ["summon", ]},
            {'id': 8, 'priority': 8, 'patterns': ["cWSSW"], 'default_target': 'nobody', 'duration': 1,
                'code': 'summon_fire_elemental', 'tags': ["summon", ]},
            {'id': 9, 'priority': 9, 'patterns': ["cSWWS"], 'default_target': 'nobody', 'duration': 1,
                'code': 'summon_ice_elemental', 'tags': ["summon", ]},
            {'id': 10, 'priority': 10, 'patterns': ["PWPWWc"], 'default_target': 'self', 'duration': 3,
                'code': 'haste', 'tags': ["permanentable", ]},
            {'id': 11, 'priority': 11, 'patterns': ["SPPc", "SPPFD"], 'default_target': 'self', 'duration': 1,
                'code': 'time_stop', 'tags': []},
            {'id': 12, 'priority': 12, 'patterns': ["WWP"], 'default_target': 'self', 'duration': 3,
                'code': 'protection', 'tags': ["permanentable", ]},
            {'id': 13, 'priority': 13, 'patterns': ["WWFP"], 'default_target': 'self', 'duration': 9999,
                'code': 'resist_heat', 'tags': []},
            {'id': 14, 'priority': 14, 'patterns': ["SSFP"], 'default_target': 'self', 'duration': 9999,
                'code': 'resist_cold', 'tags': []},
            {'id': 15, 'priority': 15, 'patterns': ["FFF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'paralysis', 'tags': ["permanentable", "mindspell", ], 'effect': 'Paralysis'},
            {'id': 16, 'priority': 16, 'patterns': ["DPP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'amnesia', 'tags': ["permanentable", "mindspell", ], 'effect': 'Amnesia'},
            {'id': 17, 'priority': 17, 'patterns': ["SWD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'fear', 'tags': ["permanentable", "mindspell", ], 'effect': 'Fear'},
            {'id': 18, 'priority': 18, 'patterns': ["DSF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'maladroitness', 'tags': ["permanentable", "mindspell", ], 'effect': 'Maladroitness'},
            {'id': 19, 'priority': 19, 'patterns': ["PSDD"], 'default_target': 'self', 'duration': 1,
                'code': 'charm_monster', 'tags': ["mindspell", ]},
            {'id': 20, 'priority': 20, 'patterns': ["PSDF"], 'default_target': 'opponent', 'duration': 1,
                'code': 'charm_person', 'tags': ["permanentable", "mindspell", ], 'effect': 'CharmPerson'},
            {'id': 21, 'priority': 21, 'patterns': ["DSFFFc"], 'default_target': 'opponent', 'duration': 6,
                'code': 'disease', 'tags': []},
            {'id': 22, 'priority': 22, 'patterns': ["DWWFWD"], 'default_target': 'opponent', 'duration': 6,
                'code': 'poison', 'tags': []},
            {'id': 23, 'priority': 23, 'patterns': ["DFW"], 'default_target': 'self', 'duration': 1,
                'code': 'cure_light_wounds', 'tags': []},
            {'id': 24, 'priority': 24, 'patterns': ["DFPW"], 'default_target': 'self', 'duration': 1,
                'code': 'cure_heavy_wounds', 'tags': []},
            {'id': 25, 'priority': 25, 'patterns': ["SPFP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'antispell', 'tags': []},
            {'id': 26, 'priority': 26, 'patterns': ["DFWFd", "DWFFd"], 'default_target': 'opponent', 'duration': 3,
                'code': 'blindness', 'tags': ["permanentable", ]},
            {'id': 27, 'priority': 27, 'patterns': ["PPws"], 'default_target': 'self', 'duration': 3,
                'code': 'invisibility', 'tags': ["permanentable", ]},
            {'id': 28, 'priority': 28, 'patterns': ["SPFPSDW"], 'default_target': 'self', 'duration': 3,
                'code': 'permanency', 'tags': ["permanentable", ]},
            {'id': 29, 'priority': 29, 'patterns': ["DWSSSP"], 'default_target': 'self', 'duration': 3,
                'code': 'delay_effect', 'tags': ["permanentable", ]},
            {'id': 30, 'priority': 30, 'patterns': ["PDWP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'remove_enchantment', 'tags': []},
            {'id': 31, 'priority': 31, 'patterns': ["P"], 'default_target': 'self', 'duration': 1,
                'code': 'shield', 'tags': []},
            {'id': 32, 'priority': 32, 'patterns': ["SD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'magic_missile', 'tags': []},
            {'id': 33, 'priority': 33, 'patterns': ["WFP"], 'default_target': 'opponent', 'duration': 1,
                'code': 'cause_light_wounds', 'tags': []},
            {'id': 34, 'priority': 34, 'patterns': ["WPFD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'cause_heavy_wounds', 'tags': []},
            {'id': 35, 'priority': 35, 'patterns': ["FSSDD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'fireball', 'tags': []},
            {'id': 36, 'priority': 36, 'patterns': ["DFFDD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'lightning_bolt', 'tags': []},
            {'id': 37, 'priority': 37, 'patterns': ["WDDc"], 'default_target': 'opponent', 'duration': 1,
                'code': 'clap_of_lightning', 'tags': []},
            {'id': 38, 'priority': 38, 'patterns': ["PWPFSSSD"], 'default_target': 'opponent', 'duration': 1,
                'code': 'finger_of_death', 'tags': []},
            {'id': 39, 'priority': 39, 'patterns': ["SWWc"], 'default_target': 'nobody', 'duration': 1,
                'code': 'fire_storm', 'tags': ["storm", ]},
            {'id': 40, 'priority': 40, 'patterns': ["WSSc"], 'default_target': 'nobody', 'duration': 1,
                'code': 'ice_storm', 'tags': ["storm", ]}
        ]
        # fmt: on

    def log_effects_bot(self, match_orders: 'DefaultOrders', match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.log_effects_bot:
        Maladroitness log instead of Confusion logs.
        Log messages related to effects that are checked at the Beginning of the Turn.

        Arguments:
            match_orders (object): WarlocksOrders instance, match orders
            match_data (object): WarlocksMatchData instance, match data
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
                if isinstance(p, WarlocksParticipant) and p.affected_by_maladroitness(match_data.current_turn):
                    match_data.add_log_entry(
                        match_data.LOG_MINDSPELLS, 'effectMaladroitness1', actor_id=p.id, target_id=p.id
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

    def is_charm_person_carried(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> bool:
        """Overrides DefaultSpellBook.is_charm_person_carried:
        never (Warlocks rule: the charmer picks the hand and gesture every turn, even under a permanent Charm Person).
        Return whether Charm Person repeats the hand and gesture of the participant's last played turn.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the victim

        Returns:
            bool: always False
        """
        return False

    def is_confusion_carried(self, match_data: 'DefaultMatchData', p: DefaultParticipant) -> bool:
        """Overrides DefaultSpellBook.is_confusion_carried:
        never (no Confusion in Warlocks: Maladroitness replaces it).
        Return whether Confusion repeats the hand and gesture of the participant's last played turn.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the participant

        Returns:
            bool: always False
        """
        return False

    def get_gesture_repeated(self, match_data: 'DefaultMatchData', p: DefaultParticipant, hand_type: int) -> str:
        """Overrides DefaultSpellBook.get_gesture_repeated:
        Anti-Spell erases the repeated gesture (Warlocks rule for Paralysis and Amnesia).
        Return the gesture a hand showed on the participant's last played turn, as an effect repeats it.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            p (object): DefaultParticipant instance, the participant
            hand_type (int): Actor.PLAYER_LEFT_HAND_ID or Actor.PLAYER_RIGHT_HAND_ID

        Returns:
            str: the gesture
        """
        prev_turn = match_data.get_turn_last_played(p.id, match_data.current_turn)
        # Anti-Spell erases the repeated gesture
        respect_antispell = True
        gesture: str = match_data.get_gesture_filtered(p.id, prev_turn, hand_type, respect_antispell)
        return gesture

    def get_gesture_options(
        self, match_data: 'DefaultMatchData', participant_id: int
    ) -> tuple[list[str], list[str]] | None:
        """Overrides DefaultSpellBook.get_gesture_options:
        Maladroitness: the left hand copies the right hand. In determine_gestures it acts after Fear and before
        Charm Person; the default steps after Fear (a repeated Confusion or Charm Person) never act in Warlocks, so it
        is applied last.
        Return, as the turn opens, the gestures whose choice can count for each of the participant's hands.

        Arguments:
            match_data (object): DefaultMatchData instance, match data
            participant_id (int): ID of the participant

        Returns:
            tuple: (left hand options, right hand options), each a list of gestures from valid_gestures: one gesture
                when it is forced, an empty list when the hand copies the other hand; None if the participant
                makes no gestures this turn
        """
        options = super().get_gesture_options(match_data, participant_id)
        # The participant makes no gestures this turn
        if options is None:
            return None
        # No effects on a time-stopped turn
        if match_data.is_current_turn_timestopped():
            return options
        p = match_data.require_participant(participant_id)
        # Maladroitness: the left hand copies the right hand
        if isinstance(p, WarlocksParticipant):
            if p.affected_by_maladroitness(match_data.current_turn):
                return [], options[1]
        return options

    def determine_gestures(self, match_orders: 'DefaultOrders', match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.determine_gestures:
        Paralysis and amnesia respect antispell (get_gesture_repeated);
        Maladroitness (LH copies RH) instead of Confusion (random hand/gesture);
        no permanent Charm Person repeat.
        Determine participants gesture for the turn.

        Based on the orders and effects they are affected with.

        Arguments:
            match_orders (object): WarlocksOrders instance, match orders
            match_data (object): WarlocksMatchData instance, match data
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
                if isinstance(p, WarlocksParticipant) and p.affected_by_maladroitness(match_data.current_turn):
                    # If participant is affected by Maladroitness, use RH gesture
                    # for both hands
                    gesture_lh = gesture_rh
                # Charm Person acts if its caster acts this turn (see is_charm_person_acting); never repeated
                # (is_charm_person_carried)
                if self.is_charm_person_acting(match_data, p):
                    # If participant is affected by Charm Person, use gesture
                    # selected by charmer for selected hand
                    order_opponent = match_orders.search_orders(
                        match_data.match_id, match_data.current_turn, p.states[match_data.current_turn]['charmed_by_id']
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

    def cast_spell_maladroitness(self, spell: Spell, match_data: 'WarlocksMatchData') -> None:

        self.cast_spell_mind_spell(spell, match_data)

    def resolve_spell_maladroitness(self, spell: Spell, match_data: 'WarlocksMatchData') -> None:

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
                target.effects[match_data.current_turn + 1]['Maladroitness'] = spell.duration
            else:
                target.effects[match_data.current_turn]['Maladroitness'] = spell.duration
            match_data.add_log_entry(
                match_data.LOG_MINDSPELLS, 'castMaladroitnessResolved', actor_id=spell.caster_id, target_id=target.id
            )

    def cast_spell_clap_of_lightning(self, spell: Spell, match_data: 'WarlocksMatchData') -> None:

        self.make_precast_target_checks(spell, match_data, True, True, True)

    def resolve_spell_clap_of_lightning(self, spell: Spell, match_data: 'WarlocksMatchData') -> None:

        caster = match_data.require_actor(spell.caster_id)
        if caster.states[match_data.current_turn]['clap_of_lightning'] > 0:
            match_data.add_log_entry(
                match_data.LOG_COUNTERS_AND_DEFLECTS, 'castClapOfLightningFizzle', actor_id=spell.caster_id
            )
        else:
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

    def resolve_spell_lightning_bolt(self, spell: Spell, match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.resolve_spell_lightning_bolt:
        No once-per-match WDDc branch (Warlocks has Clap of Lightning instead)."""

        target = match_data.get_actor_by_id(spell.target_id)
        if target is None:
            match_data.add_log_entry(match_data.LOG_TARGET_NOBODY, 'castLightningBoltNobody', actor_id=spell.caster_id)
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

    def cast_spell_confusion(self, spell: Spell, match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.cast_spell_confusion:
        not part of Warlocks rules (Maladroitness replaces Confusion)."""
        raise NotImplementedError('Confusion is not part of Warlocks rules')

    def resolve_spell_confusion(self, spell: Spell, match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.resolve_spell_confusion:
        not part of Warlocks rules (Maladroitness replaces Confusion)."""
        raise NotImplementedError('Confusion is not part of Warlocks rules')

    def check_raise_dead_finger_of_death_clash(self, match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.check_raise_dead_finger_of_death_clash:
        not part of Warlocks rules (no Raise Dead)."""
        return

    def cast_spell_raise_dead(self, spell: Spell, match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.cast_spell_raise_dead: not part of Warlocks rules."""
        raise NotImplementedError('Raise Dead is not part of Warlocks rules')

    def resolve_spell_raise_dead(self, spell: Spell, match_data: 'DefaultMatchData') -> None:
        """Overrides DefaultSpellBook.resolve_spell_raise_dead: not part of Warlocks rules."""
        raise NotImplementedError('Raise Dead is not part of Warlocks rules')
