from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from spellweavers.default.class_default_orders import DefaultOrders

from spellweavers.default.class_default_actor import DefaultActor, DefaultMonster, DefaultParticipant
from spellweavers.default.class_default_matchdata import DefaultMatchData
from spellweavers.warlocks.class_warlocks_actor import WarlocksMonster, WarlocksParticipant
from spellweavers.warlocks.class_warlocks_spellbook import WarlocksSpellBook


class WarlocksMatchData(DefaultMatchData):
    """Thin Warlocks wrapper over Default MatchData."""

    # Under RavenBlack's rules, a player can stab themselves.
    STAB_SELF_ALLOWED = True

    participant_class = WarlocksParticipant
    monster_class = WarlocksMonster
    spellbook_class = WarlocksSpellBook

    def __init__(self, match_id: int, match_seed: int | None = None) -> None:
        """Overrides DefaultMatchData.__init__: calls it, then replaces monster_types to set max_hp to start_hp + 1.
        Init match data.

        Arguments:
            match_id (int): match ID
            match_seed (int | None, optional): secret per-match seed, see MatchData.get_rng()
        """
        super().__init__(match_id, match_seed)

        self.monster_types = {
            1: {
                'start_hp': 1,
                'max_hp': 2,
                'attack_damage': 1,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            2: {
                'start_hp': 2,
                'max_hp': 3,
                'attack_damage': 2,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            3: {
                'start_hp': 3,
                'max_hp': 4,
                'attack_damage': 3,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            4: {
                'start_hp': 4,
                'max_hp': 5,
                'attack_damage': 4,
                'damage_type': DefaultActor.DAMAGE_TYPE_PHYSICAL,
                'attack_all': False,
                'initial_effects': {},
            },
            5: {
                'start_hp': 3,
                'max_hp': 4,
                'attack_damage': 3,
                'damage_type': DefaultActor.DAMAGE_TYPE_FIRE,
                'attack_all': True,
                'initial_effects': {'ResistHeat': self.DATA_PERMANENT_DURATION},
            },
            6: {
                'start_hp': 3,
                'max_hp': 4,
                'attack_damage': 3,
                'damage_type': DefaultActor.DAMAGE_TYPE_ICE,
                'attack_all': True,
                'initial_effects': {'ResistCold': self.DATA_PERMANENT_DURATION},
            },
        }

    def check_mindspells_preattack(
        self, a: DefaultMonster
    ) -> tuple[bool, bool, DefaultParticipant | DefaultMonster | None]:
        """Overrides DefaultMatchData.check_mindspells_preattack:
        Monster mindspells: Amnesia skips the attack (default: repeats last target);
        Fear prevents the attack (default: attacks anyway);
        Maladroitness prevents the attack (default: Confusion picks a random target).
        No mindspell replaces the target, so replace_flag is always False and the defender is None.
        Check mindspells pre-attack.

        Arguments:
            a (object): DefaultMonster instance, attacker
        """
        attack_flag = False
        replace_flag = False
        d = None
        if a.affected_by_paralysis(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectParalysis2', actor_id=a.id)
        elif a.affected_by_amnesia(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectAmnesia2', actor_id=a.id)
        elif a.affected_by_fear(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectFear2', actor_id=a.id)
        elif isinstance(a, WarlocksMonster) and a.affected_by_maladroitness(self.current_turn):
            self.add_log_entry(self.LOG_MINDSPELLS, 'effectMaladroitness2', actor_id=a.id)
        else:
            attack_flag = True
        return (attack_flag, replace_flag, d)

    def kill_suicided_participants(self, match_orders: 'DefaultOrders') -> None:
        """Overrides DefaultMatchData.kill_suicided_participants:
        no Confusion (Warlocks rule: Paralysis, Amnesia, Charm Person).
        Kill suicided participants.

        Set is_alive to False for participants that are affected by perm mindspell (see below) and that gave the suicide
        order.

        Arguments:
            match_orders (object): DefaultOrders instance, orders for this turn
        """
        for participant_id in self.get_ids_participants():
            order = match_orders.search_orders(self.match_id, self.current_turn, participant_id)
            if order is None:
                continue
            p = self.get_participant_by_id(participant_id)
            # Paralysis, Amnesia, CharmPerson allowed as a reason for suicide in Warlocks
            if (
                p is not None
                and (
                    p.affected_by_paralysis_permanent(self.current_turn)
                    or p.affected_by_amnesia_permanent(self.current_turn)
                    or p.affected_by_charm_person_permanent(self.current_turn)
                )
                and order.commit_suicide
            ):
                p.is_alive = False
                p.turn_destroyed = self.current_turn
                self.add_log_entry(self.LOG_ACTOR_DEATH, 'resultActorSuicides', actor_id=p.id, pronoun_owner_id=p.id)

    def process_turn_phase_cleanup(self, match_orders: 'DefaultOrders') -> None:
        """Overrides DefaultMatchData.process_turn_phase_cleanup:
        No revive_risen_participants (no Raise Dead).
        Process turn phase 3 - clean-up.

        Arguments:
            match_orders (object): WarlocksOrders instance, match orders
        """
        # Step 3.1 - destroy monsters killed in combat or by slow spells
        self.kill_monsters_eot()

        # Step 3.2 - destroy players killed in combat or by spells
        self.kill_participants_eot()

        # Step 3.3 - destroy players that suicided (while being affected by a permanent mindspell)
        self.kill_suicided_participants(match_orders)

        # Step 3.4 - destroy players that surrendered
        self.kill_surrendered_participants()

        # Step 3.5 - update next turn type
        self.set_next_turn_type()

        # Step 3.6 - destroy players that died of sickness (only if the next turn is normal)
        self.check_sickness_effects()
        self.kill_participants_eot()

        # Step 3.7 - check for game over
        self.resolve_surrenders_eot()
        self.check_match_end_eot()

        # Step 3.8 - update effects on monsters and participants
        self.update_effects_on_monsters_eot()
        self.update_effects_on_participants_eot()

    def revive_risen_participants(self) -> None:
        """Overrides DefaultMatchData.revive_risen_participants: not part of Warlocks rules (no Raise Dead)."""
        raise NotImplementedError('Raise Dead is not part of Warlocks rules')
