from class_warlocks_actor import WarlocksMatchData
from class_warlocks_spellstack import WarlocksSpellBook
from functions_output import dprint
from loc_warlocks_en import warlocksStringsEN

def tmpMakeTurn():

	# Phase 1 - cast spells

	# Step 1.1 - determine gestures for the turn
	matchSpellBook.determineGestures(ordersTurn, matchData)

	# Step 1.2 - for each participant make a list of spells that match gestures
	for participantID in ordersTurn:
		matchSpellBook.matchSpellPattern(participantID, matchGestures, matchSpellBook.spells)

	# Step 1.3 - for each participant select spells to cast (and their targets)
	for participantID in ordersTurn:
		matchSpellBook.selectSpellsForStack(ordersTurn[participantID], matchData)

	# Step 1.4 - for each participant cast delayed spells, if any and if ordered
	matchSpellBook.checkDelayedSpellCast(ordersTurn, matchData)

	# Step 1.5 - sort queue by priority 
	matchSpellBook.sortByID()

	# Step 1.6 - cast spells in queue
	matchSpellBook.castSpells(matchData)

	# Step 1.7 - pre-resolution checks
	matchSpellBook.checkMindSpellsClash(matchData)
	matchSpellBook.checkElementalSpellsClash(matchData)

	# Step 1.8 - resolve spells
	matchSpellBook.resolveSpells(matchData)

	# Phase 2 - Combat

	# Step 2.1 - remove monsters killed by fast spells
	matchData.removeDeadMonstersBeforeAttack()

	# Step 2.2 - determine attack targets
	matchData.giveAttackOrders(ordersTurn)

	# Step 2.3 - regular monster attacks
	matchData.attackPhase(1)

	# Step 2.4 - stabs
	matchData.checkStabs(ordersTurn)

	# Step 2.5 - hasted monster attacks
	matchData.attackPhase(2)

	# Step 2.6 - timestopped monster attacks
	matchData.attackPhase(3)

	# Phase 3 - Clean-up

	# Step 3.1 - remove monsters killed in combat or by slow spells
	matchData.removeDeadMonstersEOT()

	# Step 3.2 - check spell effects that occur EOT 
	matchData.checkSicknessStatuses()
	matchData.checkAntiSpellStatuses()

	# Step 3.3 - remove players killed in combat or by spells	
	matchData.removeDeadParticipants()

	# Step 3.4 - check for game over
	matchData.checkEOTMatchEnd()
	if matchData.getMatchStatus():
		return

	# Step 3.2 - check surrender
	matchData.removeSurrenderedParticipants()

	# Step 3.3 - check for game over again, after surrenders
	matchData.checkEOTMatchEnd()
	if matchData.getMatchStatus():
		return

	# Step 3.4 - update effects on monsters
	matchData.updateStatusesOnMonsters()

	# Step 3.5 - update effects on participants
	# TODO
	matchData.updateStatusesOnParticipants()
	# Slow startup spells that affect players only on the next turn
	# Haste, Timestop, Paralysis, Amnesia, Fear, Maladroitness, Charm Person
	# Permanency, Delay Effect, Disease, Poison, Blindness, Invisibility
	# However, Remove Enchantment removes them on the same turn


matchID = 123456
matchData = WarlocksMatchData(matchID)

matchData.initTextStrings(warlocksStringsEN)

currentTurn = 8
matchData.setCurrentTurn(currentTurn)

matchPlayersInit = [
{'playerID': 123, 'playerName': 'BioLogIn', 'teamID': 1},
{'playerID': 445, 'playerName': 'TestFoe', 'teamID': 2},
]
matchCreaturesInit = [
{'controllerID': 1, 'monsterType': 2, 'summonerID': 1, 'summonerHandID': 11, 'summonTurn': 4, 'attackID': 2},
{'controllerID': 2, 'monsterType': 1, 'summonerID': 2, 'summonerHandID': 22, 'summonTurn': 3, 'attackID': 1},
]
matchData.initActorsTmp(matchPlayersInit,matchCreaturesInit)

matchGestures = {
1: {
	'gesturesLH': 'DDDDDSF',
	'gesturesRH': 'DDDDDWP',
	},
2: {
	'gesturesLH': 'DDDCDDW',
	'gesturesRH': 'DDPWPPW',
}
}
matchData.initMatchGesturesTmp(matchGestures)

print('Turn ',currentTurn,' starts.')
matchData.printMatchActorsStatus()

ordersTurn = {
1: {
	'matchID': 123,
	'turnNum': 8,
	'participantID': 1,
	'gestureLH': 'W',
	'gestureRH': 'D',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': 0,
	'orderTargetRH': -1,
	'castDelayedSpell': 0,
	'attackOrders': {11: -1, 12: -1, 101: -1}

},
2: {
	'matchID': 123,
	'turnNum': 8,
	'participantID': 2,
	'gestureLH': 'S',
	'gestureRH': 'S',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': -1,
	'orderTargetRH': 2,
	'castDelayedSpell': 0,
	'attackOrders': {21: -1, 22: -1, 102: -1}
}
}

matchSpellBook=WarlocksSpellBook()

tmpMakeTurn()

matchData.printLogEntriesByTurn(currentTurn)

print('Turn ',currentTurn,' ends.')

matchData.printMatchActorsStatus()
