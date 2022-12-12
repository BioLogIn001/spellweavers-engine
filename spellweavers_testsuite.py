import unittest
import sys, os
from spellweavers_main import parseJsonGame, tmpMakeTurn

def run_test(matchJsonFname, silentRun):

	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__
	return matchData

def test_template(silentRun = 1):

	matchJsonFname = 'tests\\test_!template.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

# Dispel Magic

def test_dispel_magic_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_dispel_magic_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)

def test_dispel_magic_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_dispel_magic_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 14)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)

def test_dispel_magic_self(silentRun = 1):

	matchJsonFname = 'tests\\test_dispel_magic_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)

def test_dispel_magic_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_dispel_magic_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 14)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)

def test_dispel_magic_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_dispel_magic_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 14)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)

def test_dispel_magic_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_dispel_magic_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 14)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)

# CounterSpell

def test_counterspell_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_counterspell_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_counterspell2_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_counterspell2_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_counterspell_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_counterspell_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_counterspell_self(silentRun = 1):

	matchJsonFname = 'tests\\test_counterspell_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_counterspell_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_counterspell_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_counterspell_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_counterspell_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.isAlive == 1)

# Magic Mirror

def test_magic_mirror_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_mirror_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 13)

def test_magic_mirror_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_mirror_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_magic_mirror_self(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_mirror_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 13)

def test_magic_mirror_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_mirror_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_magic_mirror_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_mirror_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 13)
	assert(m1.isAlive == 1)

def test_magic_mirror_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_mirror_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

# Summon Goblin, Ogre, Troll, Giant

def test_summon_goblin_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 14)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 1)
	assert(m1.HP == 1)
	assert(m1.controllerID == 1)

def test_summon_goblin_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_summon_goblin_self(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 14)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 1)
	assert(m1.HP == 1)
	assert(m1.controllerID == 1)

def test_summon_goblin_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 14)
	assert(p2.HP == 15)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 1)
	assert(m1.HP == 1)
	assert(m1.controllerID == 2)

def test_summon_goblin_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	m2 = matchData.getMonsterByID(102, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 14)
	assert(m2.isAlive == 1)
	assert(m2.monsterType == 1)
	assert(m2.HP == 1)
	assert(m2.controllerID == 1)

def test_summon_goblin_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_summon_goblin_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_goblin_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 14)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 1)
	assert(m1.HP == 1)
	assert(m1.controllerID == 1)

def test_summon_ogre_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_ogre_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 13)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 2)
	assert(m1.HP == 2)
	assert(m1.controllerID == 1)

def test_summon_troll_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_troll_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 3)
	assert(m1.HP == 3)
	assert(m1.controllerID == 1)

def test_summon_giant_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_summon_giant_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 11)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 4)
	assert(m1.HP == 4)
	assert(m1.controllerID == 1)

# Summon Fire Elemental and Ice Elemental

def test_fire_elemental_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 5)
	assert(m1.HP == 3)

def test_ice_elemental_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_ice_elemental_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 6)
	assert(m1.HP == 3)

def test_fire_elemental_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 5)
	assert(m1.HP == 3)

def test_fire_elemental_self(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 5)
	assert(m1.HP == 3)

def test_fire_elemental_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 5)
	assert(m1.HP == 3)

def test_fire_elemental_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	m2 = matchData.getMonsterByID(102, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 0)
	assert(m1.HP == -2)
	assert(m2.isAlive == 1)
	assert(m2.monsterType == 5)
	assert(m2.HP == 3)

def test_fire_elemental_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 15)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 5)
	assert(m1.HP == 3)

def test_fire_elemental_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 12)
	assert(p2.HP == 12)
	assert(m1.isAlive == 1)
	assert(m1.monsterType == 5)
	assert(m1.HP == 3)

def test_fire_elemental_merge(silentRun = 1):

	matchJsonFname = 'tests\\test_fire_elemental_merge.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	m2 = matchData.getMonsterByID(102, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)
	assert(m1.monsterType == 5)
	assert(m2.isAlive == 1)
	assert(m2.monsterType == 5)

def test_ice_elemental_merge(silentRun = 1):

	matchJsonFname = 'tests\\test_ice_elemental_merge.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	m2 = matchData.getMonsterByID(102, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.isAlive == 0)
	assert(m1.monsterType == 6)
	assert(m2.isAlive == 1)
	assert(m2.monsterType == 6)

# Shield

def test_shield_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_shield_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_shield_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_shield_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 14)
	assert(p2.HP == 15)

def test_shield_self(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_shield_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 14)
	assert(p2.HP == 15)

def test_shield_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 14)
	assert(p2.HP == 15)

def test_shield_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == 1)
	assert(m1.isAlive == 1)

def test_shield_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_shield_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == 1)
	assert(m1.isAlive == 1)

# Magic Missile

def test_magic_missile_shielded(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_shielded.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_magic_missile_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 14)
	assert(p2.HP == 15)

def test_magic_missile_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 14)

def test_magic_missile_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_magic_missile_self(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 14)
	assert(p2.HP == 15)

def test_magic_missile_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 14)

def test_magic_missile_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_magic_missile_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == 0)
	assert(m1.isAlive == 0)

def test_magic_missile_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_magic_missile_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == 0)
	assert(m1.isAlive == 0)

# Cause Light Wounds

def test_cause_lwounds_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_lwounds_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_cause_lwounds_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 13)

def test_cause_lwounds_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_lwounds_self(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_cause_lwounds_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 13)

def test_cause_lwounds_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_lwounds_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -1)
	assert(m1.isAlive == 0)

def test_cause_lwounds_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -1)
	assert(m1.isAlive == 0)

# Cause Heavy Wounds

def test_cause_hwounds_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_hwounds_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 12)
	assert(p2.HP == 15)

def test_cause_hwounds_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 12)

def test_cause_hwounds_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_hwounds_self(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 12)
	assert(p2.HP == 15)

def test_cause_hwounds_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 12)

def test_cause_hwounds_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_hwounds_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -2)
	assert(m1.isAlive == 0)

def test_cause_hwounds_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_hwounds_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -2)
	assert(m1.isAlive == 0)

# Lightning Bolt

def test_lightning_bolt_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_lightning_bolt_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 10)
	assert(p2.HP == 15)

def test_lightning_bolt_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

def test_lightning_bolt_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_lightning_bolt_self(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 10)
	assert(p2.HP == 15)

def test_lightning_bolt_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

def test_lightning_bolt_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_lightning_bolt_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -4)
	assert(m1.isAlive == 0)

def test_lightning_bolt_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_lightning_bolt_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -4)
	assert(m1.isAlive == 0)

# Clap of Lightning

def test_clap_lightning_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_clap_lightning_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 10)
	assert(p2.HP == 15)

def test_clap_lightning_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

def test_clap_lightning_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_clap_lightning_self(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 10)
	assert(p2.HP == 15)

def test_clap_lightning_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

def test_clap_lightning_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_clap_lightning_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -4)
	assert(m1.isAlive == 0)

def test_clap_lightning_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -4)
	assert(m1.isAlive == 0)

def test_clap_lightning_double(silentRun = 1):

	matchJsonFname = 'tests\\test_clap_lightning_double.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

# Fireball

def test_fireball_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_fireball_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 10)
	assert(p2.HP == 15)

def test_fireball_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

def test_fireball_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_fireball_self(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 10)
	assert(p2.HP == 15)

def test_fireball_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 10)

def test_fireball_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_fireball_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -4)
	assert(m1.isAlive == 0)

def test_fireball_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -4)
	assert(m1.isAlive == 0)

def test_fireball_resistheat(silentRun = 1):

	matchJsonFname = 'tests\\test_fireball_resistheat.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

# Finger of Death

def test_fod_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_countered.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 0)

def test_fod_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_mirrored.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 0)
	assert(p2.isAlive == 1)

def test_fod_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_deftarget.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 0)

def test_fod_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_nobody.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 1)

def test_fod_self(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_self.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 0)
	assert(p2.isAlive == 1)

def test_fod_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_oppo.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 0)

def test_fod_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_fakesummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 1)

def test_fod_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_newsummon.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 1)
	assert(m1.isAlive == 0)

def test_fod_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_fod_monster.json'
	matchData = run_test(matchJsonFname, silentRun)
	p1 = matchData.getParticipantByID(1, 0)
	p2 = matchData.getParticipantByID(2, 0)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.isAlive == 1)
	assert(p2.isAlive == 1)
	assert(m1.isAlive == 0)


matchID = 123456
matchPlayersInit = [
	{'playerID': 123, 'playerName': 'BioLogIn', 'gender': 1, 'teamID': 1},
	{'playerID': 445, 'playerName': 'TestFoe', 'gender': 0, 'teamID': 2},
]

# General test, 10 turns of -/-

test_template()

# Dispel Magic
test_dispel_magic_deftarget()
test_dispel_magic_nobody()
test_dispel_magic_self()
test_dispel_magic_oppo()
test_dispel_magic_fakesummon()
test_dispel_magic_monster()

# CounterSpell
test_counterspell_deftarget()
test_counterspell2_deftarget()
test_counterspell_nobody()
test_counterspell_self()
test_counterspell_oppo()
test_counterspell_monster()

# Magic Mirror
test_magic_mirror_deftarget()
test_magic_mirror_nobody()
test_magic_mirror_self()
test_magic_mirror_oppo()
test_magic_mirror_monster()
test_magic_mirror_countered()

# Summon Goblin, Ogre, Troll, Giant

test_summon_goblin_deftarget()
test_summon_goblin_nobody()
test_summon_goblin_self()
test_summon_goblin_oppo()
test_summon_goblin_monster()
test_summon_goblin_countered()
test_summon_goblin_mirrored()
test_summon_ogre_deftarget()
test_summon_troll_deftarget()
test_summon_giant_deftarget()

# Summon Fire Elemental, Ice Elemental

test_fire_elemental_deftarget()
test_fire_elemental_nobody()
test_fire_elemental_self()
test_fire_elemental_oppo()
test_fire_elemental_monster()
test_fire_elemental_countered()
test_fire_elemental_mirrored()
test_fire_elemental_merge()
test_ice_elemental_deftarget()
test_ice_elemental_merge()

# Shield
test_shield_deftarget()
test_shield_nobody()
test_shield_self()
test_shield_oppo()
test_shield_fakesummon()
test_shield_newsummon()
test_shield_monster()
test_shield_countered()
test_shield_mirrored()

# Magic Missle
test_magic_missile_deftarget()
test_magic_missile_nobody()
test_magic_missile_self()
test_magic_missile_oppo()
test_magic_missile_fakesummon()
test_magic_missile_newsummon()
test_magic_missile_monster()
test_magic_missile_shielded()
test_magic_missile_mirrored()

# Cause Light Wounds
test_cause_lwounds_deftarget()
test_cause_lwounds_nobody()
test_cause_lwounds_self()
test_cause_lwounds_oppo()
test_cause_lwounds_fakesummon()
test_cause_lwounds_newsummon()
test_cause_lwounds_monster()
test_cause_lwounds_countered()
test_cause_lwounds_mirrored()

# Cause Heavy Wounds
test_cause_hwounds_deftarget()
test_cause_hwounds_nobody()
test_cause_hwounds_self()
test_cause_hwounds_oppo()
test_cause_hwounds_fakesummon()
test_cause_hwounds_newsummon()
test_cause_hwounds_monster()
test_cause_hwounds_countered()
test_cause_hwounds_mirrored()

# Lightning Bolt
test_lightning_bolt_deftarget()
test_lightning_bolt_nobody()
test_lightning_bolt_self()
test_lightning_bolt_oppo()
test_lightning_bolt_fakesummon()
test_lightning_bolt_newsummon()
test_lightning_bolt_monster()
test_lightning_bolt_countered()
test_lightning_bolt_mirrored()

# Clap of Lightning
test_clap_lightning_deftarget()
test_clap_lightning_nobody()
test_clap_lightning_self()
test_clap_lightning_oppo()
test_clap_lightning_fakesummon()
test_clap_lightning_newsummon()
test_clap_lightning_monster()
test_clap_lightning_double()
test_clap_lightning_countered()
test_clap_lightning_mirrored()

# Fireball
test_fireball_deftarget()
test_fireball_nobody()
test_fireball_self()
test_fireball_oppo()
test_fireball_fakesummon()
test_fireball_newsummon()
test_fireball_monster()
test_fireball_resistheat()
test_fireball_countered()
test_fireball_mirrored()

# Finger of Death
test_fod_deftarget()
test_fod_nobody()
test_fod_self()
test_fod_oppo()
test_fod_fakesummon()
test_fod_newsummon()
test_fod_monster()
test_fod_countered()
test_fod_mirrored()
