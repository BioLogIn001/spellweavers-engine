from class_warlocks_actor import WarlocksMatchData
from class_warlocks_spellstack import WarlocksSpellBook
from loc_warlocks_en import warlocksStringsEN, warlocksMonsterNamesEN, warlocksMonsterClassesEN
from functions_json import Orders
from functions_output import dprint

def tmpMakeTurn(matchOrders, matchSpellBook, matchData):

	matchSpellBook.clearStack()

	# Phase 1 - cast spells

	# Step 1.0 - print effects for the turn

	# Step 1.1 - determine gestures for the turn
	matchSpellBook.determineGestures(matchOrders, matchData)

	matchSpellBook.logEffectsSOT(matchOrders, matchData)
	matchSpellBook.logGestureMessages(matchData)

	# Step 1.2 - for each participant make a list of spells that match gestures
	for participantID in matchData.getListOfParticipantsIDs():
		matchSpellBook.matchSpellPattern(participantID, matchData, matchSpellBook.spells)
	
	# Step 1.3 - for each participant select spells to cast (and their targets)
	matchSpellBook.selectSpellsForStack(matchOrders, matchData)

	# Step 1.4 - for each participant cast delayed spells, if any and if ordered
	matchSpellBook.checkDelayedSpellCast(matchOrders, matchData)

	# Step 1.5 - sort queue by priority 
	matchSpellBook.sortByID()

	# Step 1.6 - cast spells in queue
	matchSpellBook.castSpells(matchData)

	# Step 1.7 - pre-resolution checks (elem)
	matchSpellBook.checkElementalSpellsClash(matchData)

	# Step 1.8 - resolve spells
	matchSpellBook.resolveSpells(matchData)

	# Step 1.9 - post-resolution checks (mindspells)
	matchSpellBook.checkMindSpellsClash(matchData)

	# Phase 2 - Combat

	# Step 2.1 - remove monsters killed by fast spells
	matchData.removeDeadMonstersBeforeAttack()

	# Step 2.2 - determine attack targets
	matchData.giveAttackOrders(matchOrders)

	#TODO if a monster is summoned during timestopped turn, would it attack on this timestopped turn? check RB
	if matchData.setCurrentTurnType == 1:
		# Step 2.3 - regular monster attacks
		matchData.attackPhase(1)

	# Step 2.4 - stabs
	matchData.checkStabs(matchOrders)

	if matchData.setCurrentTurnType == 1:
		# Step 2.5 - hasted monster attacks
		matchData.attackPhase(2)

	if matchData.setCurrentTurnType == 1:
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
	matchData.removeSurrenderedParticipants(matchData.currentTurn)

	# Step 3.3 - check for game over again, after surrenders
	matchData.checkEOTMatchEnd()
	if matchData.getMatchStatus():
		return

	# Step 3.4 - update effects on monsters
	matchData.updateStatusesOnMonsters()

	# Step 3.5 - update effects on participants
	matchData.updateStatusesOnParticipantsEOT()

def parseJsonGame(matchID, matchPlayersInit, matchJsonFname):

	matchData = WarlocksMatchData(matchID)

	matchData.initTextStrings(warlocksStringsEN)

	currentTurn = 1
	matchData.setCurrentTurn(currentTurn)

	matchData.initMonsterNames(warlocksMonsterNamesEN, warlocksMonsterClassesEN)

	matchData.initActorsTmp(matchPlayersInit)

	matchSpellBook = WarlocksSpellBook()

	while 1:

		matchData.setCurrentTurnType()
		validParticipantIDs = matchData.getListOfParticipantsIDsActiveThisTurn()

		print('Turn '+ str(matchData.currentTurn) + '.')
		#print('Expecting orders from participants: ' + ', '.join(map(str, validParticipantIDs)) + '.')

		matchOrders = Orders(matchJsonFname)
		data = matchOrders.loadRawOrdersFromJSON()
		matchOrders.validateOrders(data, matchData.matchID, matchData.currentTurn, validParticipantIDs, 
									matchSpellBook.validGestures, matchSpellBook.validSpellIDs)

		missingOrders = []
		for p in validParticipantIDs:
			order = matchOrders.searchOrders(matchData.matchID, matchData.currentTurn, p)
			if order is not None:
				pass
			else:
				missingOrders.append(p)

		#print('Found orders from participants: ' + ', '.join(map(str,receivedOrders)) + '.')

		if len(missingOrders) == 0:
			#print('All orders received, processing with casting spells for the turn.')
			pass
		else:
			print('Missing orders from participants: ' + ', '.join(map(str,missingOrders)) + '.')
			break

		tmpMakeTurn(matchOrders, matchSpellBook, matchData)

		matchData.printLogEntriesByTurn(matchData.currentTurn)

		matchData.printMatchActorsStatus()

		print(' ')

		matchData.setCurrentTurn(matchData.currentTurn + 1)

	return matchData

if __name__ == '__main__':

	matchID = 123456
	matchPlayersInit = [
	{'playerID': 123, 'playerName': 'BioLogIn', 'gender': 1, 'teamID': 1},
	{'playerID': 445, 'playerName': 'TestFoe', 'gender': 0, 'teamID': 2},
	]
	#matchJsonFname = 'match_orders.json'
	matchJsonFname = 'test_timestop.json'

	matchData = parseJsonGame(matchID, matchPlayersInit, matchJsonFname)
