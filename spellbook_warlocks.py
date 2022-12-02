from class_warlocks_actor import WarlocksMatchData
from class_warlocks_spellstack import WarlocksSpellBook
from functions_output import dprint

def tmpMakeTurn():

	matchSpellBook.determineGestures(ordersTurn,matchData)

	#check for surrenders
	matchSpellBook.checkStateSurrenderGestures(matchData)

	for participantID in ordersTurn:
		matchSpellBook.matchSpellPattern(participantID,matchGestures,matchSpellBook.spells)

	for participantID in ordersTurn:
		matchSpellBook.selectSpellsForStack(ordersTurn[participantID],matchData)

	#check for casting stored spells
	matchSpellBook.checkDelayedSpellCast(ordersTurn,matchData)

	#sort stack by priority = by ID
	matchSpellBook.sortByID()

	#attemps to cast spells on stack
	matchSpellBook.castSpells(matchData)

	#make pre-resolution checks - multiple mindspells, multiple elemental spells, etc
	matchSpellBook.checksBeforeResolution(matchData)

	#resolve spells that were successfully cast
	matchSpellBook.resolveSpells(matchData)

	matchSpellBook.checksAfterResolution(matchData)

	matchData.destroyMonstersBeforeAttack()

	matchData.giveAttackOrders(ordersTurn)

	matchData.attackPhase()

	#TODO add stabs to checksAfterCombat
	matchData.checksAfterCombat()

	matchData.checkEOTDeathActors()

	matchData.checkEOTMatchEnd()

	matchData.checkEOTSurrenders()

	matchData.checkEOTMatchEnd()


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
	'gestureRH': 'P',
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
	'gestureLH': 'S',
	'gestureRH': 'S',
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

print('Turn ',currentTurn,' ends.')
matchData.printMatchActorsStatus()
