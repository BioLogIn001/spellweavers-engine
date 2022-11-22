from spellbook_warlocks import WarlocksParticipants, WarlocksMonsters, WarlocksSpellBook, WarlocksSpellStack
#from globals import matchParticipants, matchMonsters

def tmpInitMatchActors():

	matchPlayersInit=[
{'playerID': 123, 'playerName': 'BioLogIn', 'teamID': 1},
{'playerID': 445, 'playerName': 'TestFoe', 'teamID': 2}
]
	for p in matchPlayersInit:
		matchParticipants.addParticipant(p['playerID'], p['playerName'], p['teamID'])
	for p in matchParticipants.participantList:
		p.printParticipantStatus()

	matchCreaturesInit=[
{'controllerID': 1, 'monsterType': 2},
{'controllerID': 2, 'monsterType': 1}
]
	for c in matchCreaturesInit:
		matchMonsters.addMonster(c['controllerID'], c['monsterType'])

	for c in matchMonsters.monsterList:
		c.printMonsterStatus()

	aliveParticipantsIDs=matchParticipants.getAliveParticipantsIDs()
	aliveParticipantsHandsIDs=matchParticipants.getAliveParticipantsHandsIDs()
	aliveMonstersIDs=matchMonsters.getAliveMonstersIDs()
	aliveTargetsIDs=aliveParticipantsIDs+aliveParticipantsHandsIDs+aliveMonstersIDs

def tmpMakeTurn():

	ordersTurn = {
1: {
	'participantID': 1,
	'gesturesLH': 'DDDD', #consider gesture orders parsed and attached for now
	'gesturesRH': 'DDDD',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': -1,
	'orderTargetRH': -1,
	'castDelayedSpell': 0
},
2: {
	'participantID': 2,
	'gesturesLH': 'DDDD', #consider gesture orders parsed and attached for now
	'gesturesRH': 'PSFW',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': -1,
	'orderTargetRH': -1,
	'castDelayedSpell': 0
}
}

	currentSpellBook=WarlocksSpellBook()

	spellStack=WarlocksSpellStack()

	for participantID in ordersTurn:
		matchedSpells=currentSpellBook.matchSpellPattern(ordersTurn[participantID]['gesturesLH'],ordersTurn[participantID]['gesturesRH'])
		aliveOpponentsMatchIDs=matchParticipants.getAliveOpponentsIDs(participantID)
		currentSpellBook.selectSpellsForStack(matchedSpells,ordersTurn[participantID],aliveTargetsIDs,aliveOpponentsMatchIDs,spellStack)
		if ordersTurn[participantID]['castDelayedSpell']:
			currentSpellBook.putDelayedSpellOnStack(participantID)

	# TODO check for SBE stabs and surrender
	"""
	if not castSpellBH: # if player shown P/P, but selected matching spells for LH or RH, we have missed Surrender; 
		for spell in matchedSpells['possibleSpellsLH']: # check spells in LH
			if spell.ID==42: # check for Surrender
				castSpellBH=spell # replace current spell
				break # no need to check further or check RH
	"""

	spellStack.sortByID() # sort spells by ID = priority

	spellStack.printAllSpellsCastText()

	spellStack.resolve(currentSpellBook)

matchParticipants=WarlocksParticipants()
matchMonsters=WarlocksMonsters()

aliveParticipantsIDs=aliveParticipantsHandsIDs=aliveMonstersIDs=aliveTargetsIDs=[]

tmpInitMatchActors()

tmpMakeTurn()