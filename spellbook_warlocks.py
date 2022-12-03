from class_warlocks_actor import WarlocksMatchData
from class_warlocks_spellstack import WarlocksSpellBook
from functions_output import dprint

def tmpMakeTurn():

	# Phase 1 - cast spells

	# Step 1.1 - determine gestures
	matchSpellBook.determineGestures(ordersTurn, matchData)

	# Step 1.2 - for each participant make a list of spells that match gestures
	for participantID in ordersTurn:
		matchSpellBook.matchSpellPattern(participantID, matchGestures, matchSpellBook.spells)

	# Step 1.3 - for each participant select spells to cast (and their targets)
	for participantID in ordersTurn:
		matchSpellBook.selectSpellsForStack(ordersTurn[participantID], matchData)

	# Step 1.4 - for each participant cast delayed spells, if any and if ordered
	matchSpellBook.checkDelayedSpellCast(ordersTurn, matchData)
	# BioLogIn casts his banked Time Stop at himself.

	# Step 1.5 - sort queue by priority 
	matchSpellBook.sortByID()

	# Step 1.6 - cast spells in queue
	matchSpellBook.castSpells(matchData)

	# Steps 1.7, 1.8 - pre-resolution checks (multiple mindspells, elemental spells)
	# TODO split
	matchSpellBook.checksBeforeResolution(matchData)

	# Step 1.9 - resolve spells
	matchSpellBook.resolveSpells(matchData)

	#matchSpellBook.checksAfterResolution(matchData)

	# Phase 2 - Combat

	# Step 2.1 - remove monsters killed by fast spells
	matchData.destroyMonstersBeforeAttack()

	# Step 2.2 - determine attack targets
	matchData.giveAttackOrders(ordersTurn)

	# Step 2.3 - regular monster attacks
	matchData.attackPhase()

	# Step 2.4 - stabs
	#TODO

	# Step 2.5 - hasted monster attacks - merge into general attack phase?
	#BioLogIn casts Haste at Tricky Goblin.
	#xade wiggles the fingers of his left hand.
	#xade wiggles the fingers of his right hand.
	#xade casts Charm Person at BioLogIn.
	#Tricky Goblin speeds up!
	#BioLogIn looks intrigued by xade.
	#BioLogIn directs Tricky Goblin to attack xade.
	#Tricky Goblin attacks xade for 1 damage.
	#In a burst of speed, Tricky Goblin attacks xade for 1 damage.

	# Step 2.6 - timestopped monster attacks - merge into general attack phase?
	#Toyotami casts Time Stop at Green Goblin.
	#Green Goblin flickers out of time!
	#BioLogIn is covered by a shimmering shield.
	#Toyotami directs Green Goblin to attack BioLogIn.
	#Green Goblin attacks BioLogIn, but is deflected by a shield.
	#Outside time, Green Goblin does 1 damage to BioLogIn.

	# Step 2.7 - remove monsters killed in combat or by slow spells
	# Step 2.8 - remove players killed in combat or by spells	
	# TODO split into mark and kill monsters, mark and kill participants
	# TODO move effects to cleanup
	matchData.checksAfterCombat()
	matchData.checkEOTDeathActors()

	# Phase 3 - Clean-up

	# Step 3.1 - check for game over
	matchData.checkEOTMatchEnd()

	# Step 3.2 - check surrender
	# TODO merge
	matchSpellBook.checkStateSurrenderGestures(matchData)
	matchData.checkEOTSurrenders()

	# Step 3.3 - check for game over again, after surrenders
	matchData.checkEOTMatchEnd()

	# Step 3.4 - update effects on monsters
	# TODO

	# Step 3.5 - update effects on participants
	# TODO
	# Slow startup spells that affect players only on the next turn
	# Haste, Timestop, Paralysis, Amnesia, Fear, Maladroitness, Charm Person
	# Permanency, Delay Effect, Disease, Poison, Blindness, Invisibility
	# However, Remove Enchantment removes them on the same turn
	# In this implementation, for reasons of SBE (surrender, stabs), AntiSpell should also be applied here


matchID=123
matchData=WarlocksMatchData(matchID)

currentTurn=6
matchData.setCurrentTurn(currentTurn)

matchPlayersInit=[
{'playerID': 123, 'playerName': 'BioLogIn', 'teamID': 1},
{'playerID': 445, 'playerName': 'TestFoe', 'teamID': 2}
]
matchCreaturesInit=[
{'controllerID': 1, 'monsterType': 2, 'summonerID': 1, 'summonerHandID': 11, 'summonTurn': 4, 'attackID': 2},
{'controllerID': 2, 'monsterType': 1, 'summonerID': 2, 'summonerHandID': 22, 'summonTurn': 3, 'attackID': 1}
]
matchData.initActorsTmp(matchPlayersInit,matchCreaturesInit)

matchGestures= {
1: {
	'gesturesLH': 'DDDDSW',
	'gesturesRH': 'DDDDWP',
	},
2: {
	'gesturesLH': 'DDCDDW',
	'gesturesRH': 'DSCPPW',
}
}
matchData.initMatchGesturesTmp(matchGestures)

print('Turn ',currentTurn,' starts.')
matchData.printMatchActorsStatus()

ordersTurn = {
1: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 1,
	'gestureLH': 'D',
	'gestureRH': 'D',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': -1,
	'orderTargetRH': -1,
	'castDelayedSpell': 0,
	'attackOrders': {11: -1, 12: -1, 101: 2}

},
2: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 2,
	'gestureLH': 'D',
	'gestureRH': 'D',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': -1,
	'orderTargetRH': 0,
	'castDelayedSpell': 0,
	'attackOrders': {21: -1, 22: -1, 102: 1}
}
}

matchSpellBook=WarlocksSpellBook()

tmpMakeTurn()

matchData.printLogEntriesByTurn(currentTurn)

print('Turn ',currentTurn,' ends.')
matchData.printMatchActorsStatus()
