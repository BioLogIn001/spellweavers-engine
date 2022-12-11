import unittest
import sys, os
from spellweavers_main import parseJsonGame, tmpMakeTurn

def test_cause_lwounds_countered(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_countered.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_lwounds_mirrored(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_mirrored.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_cause_lwounds_deftarget(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_deftarget.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 13)

def test_cause_lwounds_nobody(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_nobody.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_lwounds_self(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_self.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 13)
	assert(p2.HP == 15)

def test_cause_lwounds_oppo(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_oppo.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 13)

def test_cause_lwounds_fakesummon(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_fakesummon.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	assert(p1.HP == 15)
	assert(p2.HP == 15)

def test_cause_lwounds_newsummon(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_newsummon.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -1)
	assert(m1.isAlive == 0)

def test_cause_lwounds_monster(silentRun = 1):

	matchJsonFname = 'tests\\test_cause_lwounds_newsummon.json'
	print('Testing',matchJsonFname)
	if silentRun == 1:
		sys.stdout = open(os.devnull, 'w')
	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
	if silentRun == 1:
		sys.stdout = sys.__stdout__

	p1 = matchData.getParticipantByID(1)
	p2 = matchData.getParticipantByID(2)
	m1 = matchData.getMonsterByID(101, 0)
	assert(p1.HP == 15)
	assert(p2.HP == 15)
	assert(m1.HP == -1)
	assert(m1.isAlive == 0)


matchID = 123456
matchPlayersInit = [
	{'playerID': 123, 'playerName': 'BioLogIn', 'gender': 1, 'teamID': 1},
	{'playerID': 445, 'playerName': 'TestFoe', 'gender': 0, 'teamID': 2},
]

test_cause_lwounds_countered()

test_cause_lwounds_mirrored()

test_cause_lwounds_deftarget()

test_cause_lwounds_nobody()

test_cause_lwounds_self()

test_cause_lwounds_oppo()

test_cause_lwounds_fakesummon()

test_cause_lwounds_newsummon()

test_cause_lwounds_monster()
