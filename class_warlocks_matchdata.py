import random
from class_matchdata import MatchData
from class_warlocks_actor import WarlocksParticipant, WarlocksMonster


class WarlocksMatchData(MatchData):
	'''This class contains current match state, with some exceptions.
	- matchID and currentTurn are obvious.
	- participantList and monsterList contain all match actors, alive or dead.
	- matchGestures contain history of gestures for all players all hands.
	- matchLog contain history of all events happened
	- textStings contains all warlocks text strings in the current loc
	TODO Currently of all match info only matchOrders are not stored here (consider).
	'''
	
	def __init__(self, matchID):
	
		MatchData.__init__(self, matchID)

		self.currentTurnType = 1 # 1 - normal, 2 - hasted, 3 - timestopped
		self.prevTurnType = 1

		self.handIDOffset = 10
		self.monsterIDOffset = 100

		self.monsterTypes = {
1: {'startHP': 1, 'maxHP': 2, 'attackDamage': 1, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
2: {'startHP': 2, 'maxHP': 3, 'attackDamage': 2, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
3: {'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
4: {'startHP': 4, 'maxHP': 5, 'attackDamage': 4, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} },
5: {'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Fire', 'attacksAll': 1, 'initialStatuses' : {'ResistHeat': 9999}}, 
6: {'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Ice', 'attacksAll': 1, 'initialStatuses' : {'ResistCold': 9999}}
}

	# INIT and ADD functions

	def initActorsTmp(self, participants):

		for p in participants:
			pronouns = self.getPronouns(p['gender'])

			newParticipant = self.createParticipant(p['playerID'], p['playerName'], p['teamID'])
			newParticipant.setIDs(self.getNextParticipantID())
			newParticipant.setHandIDs(self.handIDOffset)
			newParticipant.pronounA = pronouns[0]
			newParticipant.pronounB = pronouns[1]
			newParticipant.pronounC = pronouns[2]
			self.participantList.append(newParticipant)

	def initMonsterNames(self, monsterNamesLoc, monsterClassesLoc):

		for monsterType in [1,2,3,4,5,6]:
			# We import localized names and then shuffle them using matchID
			# as a seed, so that for each match order or names is different,
			# but it is always the same if loading the same match data
			self.matchMonsterNames[monsterType] = monsterNamesLoc[monsterType]
			random.Random(self.matchID).shuffle(self.matchMonsterNames[monsterType])

		for monsterType in [1,2,3,4,5,6]:
			self.matchMonsterClasses[monsterType] = monsterClassesLoc[monsterType]

	def createParticipant(self, playerID, playerName, teamID):

		newParticipant = WarlocksParticipant(playerID, playerName, teamID)
		return newParticipant

	def createMonster(self, controllerID, monsterType, 
					summonerID, summonerHandID, summonTurn, 
					pronounA, pronounB, pronounC):

		newMonster = None
		if monsterType in self.monsterTypes:
			newMonster = WarlocksMonster(self.monsterTypes, controllerID, monsterType, 
											summonerID, summonerHandID, summonTurn,
											pronounA, pronounB, pronounC)
		return newMonster

	# GET functions

	def getGestureLogEntry(self, gestureLH, gestureRH):

		textLH = ''
		textRH = ''

		if gestureLH == 'C' and gestureRH == 'C':
			textLH = 'gestureC'
			return (textLH, textRH)

		match gestureLH:
			case '-':
				textLH = 'gestureN'
			case 'C':
				textLH = 'gestureC2'
			case 'D':
				textLH = 'gestureD'
			case 'F':
				textLH = 'gestureF'
			case 'P':
				textLH = 'gestureP'
			case 'S':
				textLH = 'gestureS'
			case 'W':
				textLH = 'gestureW'
			case '>':
				textLH = 'gestureT'

		match gestureRH:
			case '-':
				textRH = 'gestureN'
			case 'C':
				textRH = 'gestureC2'
			case 'D':
				textRH = 'gestureD'
			case 'F':
				textRH = 'gestureF'
			case 'P':
				textRH = 'gestureP'
			case 'S':
				textRH = 'gestureS'
			case 'W':
				textRH = 'gestureW'
			case '>':
				textRH = 'gestureT'

		return (textLH, textRH)

	def getListOfParticipantsIDsHasted(self):
		
		l = []
		for pID in self.getListOfParticipantsIDs():
			p = self.getParticipantByID(pID)
			if p.affectedByHaste():
				l.append(pID)
		return l

	def getListOfParticipantsIDsTimestopped(self):
		
		l = []
		for pID in self.getListOfParticipantsIDs():
			p = self.getParticipantByID(pID)
			if p.affectedByTimeStop():
				l.append(pID)
		return l

	def getListOfParticipantsIDsActiveThisTurn(self):
		
		if self.isCurrentTurnTimestopped():
			return self.getListOfParticipantsIDsTimestopped()
		if self.isCurrentTurnHasted():
			return self.getListOfParticipantsIDsHasted()
		return self.getListOfParticipantsIDs()

	def isCurrentTurnHasted(self):

		if self.currentTurnType == 2:
			return 1
		else:
			return 0

	def isCurrentTurnTimestopped(self):

		if self.currentTurnType == 3:
			return 1
		else:
			return 0

	# SET functions
	
	def setCurrentTurnType(self):

		self.prevTurnType = self.currentTurnType

		if self.getListOfParticipantsIDsTimestopped():
			self.currentTurnType = 3 # timestopped
		elif self.getListOfParticipantsIDsHasted():
			if self.prevTurnType == 2:
				self.currentTurnType = 1 # normal
			else:	
				self.currentTurnType = 2 # hasted
		else:
			self.currentTurnType = 1 # normal

	# GAME LOGIC functions #TODO rework names and maybe move functions

	def removeDeadMonstersBeforeAttack(self):

		for m in self.monsterList:
			if m.isAlive and (m.destroyBeforeAttack == 1):
				m.isAlive = 0
				self.addLogEntry(m.ID, 11, 'resultActorDies', name=m.name)

	def removeDeadMonstersEOT(self):

		for m in self.monsterList:
			if m.isAlive and (m.HP <= 0 or m.destroyEOT == 1):
				m.isAlive = 0 
				self.addLogEntry(m.ID, 11, 'resultActorDies', name = m.name)

	def removeDeadParticipants(self):

		for p in self.participantList:
			if p.isAlive and (p.HP <= 0 or p.destroyEOT == 1):
				p.isAlive = 0
				self.addLogEntry(p.ID, 11, 'resultActorDies', name = p.name)

	def checkSicknessStatuses(self):

		# TODO here and near replace with for pID in self.getListOfParticipantsIDs():
		for p in self.participantList:
			if p.isAlive:
				if p.statuses['Disease'] == 1:
					self.addLogEntry(p.ID, 9, 'effectDiseaseFatal', name = p.name)
					p.destroyEOT = 1

				if p.statuses['Poison'] == 1:
					self.addLogEntry(p.ID, 9, 'effectPoisonFatal', name = p.name)
					p.destroyEOT = 1

	def checkAntiSpellStatuses(self):

		for p in self.participantList:
			if p.isAlive:
				if p.statuses['AntiSpell'] == 1:
					self.setGestures(p.ID, self.currentTurn, '-', '-')
					#self.setLastGesturesByID(p.ID, '-', '-')

	def checkSuicides(self, matchOrders):

		for pID in self.getListOfParticipantsIDs():
			order = matchOrders.searchOrders(self.matchID, self.currentTurn, pID)
			p = self.getParticipantByID(pID)
			if (p.affectedByPermanentMindspell()) and (order.commitSuicide == 1):
				p.isAlive = 0
				self.addLogEntry(p.ID, 11, 'resultActorSuicides', name = p.name)

	def updateStatusesOnMonsters(self):

		for m in self.monsterList:
			if m.isAlive:
				for s in m.statuses:
					if not self.isCurrentTurnTimestopped():
						m.decreaseStatus(s)
				m.stateMindSpellsThisTurn = 0

	def updateStatusesOnParticipantsEOT(self):

		# Tmp determine next turn type
		nextTurnType = 1
		nextTurnHasteCounter = 0
		nextTurnTimeStopCounter = 0
		for p in self.participantList:
			if p.isAlive:
				if (p.statuses['TimeStop'] > 1 
						or (p.statuses['TimeStop'] == 1 and self.currentTurnType == 1) 
						or p.statusesNext['TimeStop']):
					nextTurnTimeStopCounter += 1
				if (p.statuses['Haste'] > 1 
						or (p.statuses['Haste'] == 1 and self.currentTurnType == 1) 
						or p.statusesNext['Haste']):
					nextTurnHasteCounter += 1
		if nextTurnTimeStopCounter:
			nextTurnType = 3
		elif nextTurnHasteCounter:
			nextTurnType = 2

		for p in self.participantList:
			if p.isAlive:
				for s in p.statuses:

					if s == 'Blindness' and p.statuses[s] == 1:
						self.addLogEntry(p.ID, 8, 'effectBlindness2', name = p.name)
					if s == 'Invisibility' and p.statuses[s] == 1:
						self.addLogEntry(p.ID, 8, 'effectInvisibility2', name = p.name)

					#if self.currentTurnType in [1, 2] or s == 'TimeStop':
					if (((self.currentTurnType in [1]) and nextTurnType == 1)
						or (self.currentTurnType in [2, 3])):
						p.decreaseStatus(s)

					if s in p.statusesNext and (p.statusesNext[s] > p.statuses[s]):
						p.statuses[s] = p.statusesNext[s]
						p.statusesNext[s] = 0
						
					if s == 'Blindness' and p.statuses[s] == 3:
						self.addLogEntry(p.ID, 8, 'effectBlindness1', name = p.name)
					if s == 'Invisibility' and p.statuses[s] == 3:
						self.addLogEntry(p.ID, 8, 'effectInvisibility1', name = p.name)

				p.paralyzedByIDPrev = p.paralyzedByID
				p.paralyzedByID = p.paralyzedByIDNext
				p.paralyzedByIDNext = 0
				p.paralyzedHandIDPrev = p.paralyzedHandID
				p.paralyzedHandID = 0
				
				p.charmedByID = p.charmedByIDNext
				p.charmedByIDNext = 0
		
				p.stateMindSpellsThisTurn = 0
				p.stateFireStormsThisTurn = 0
				p.stateIceStormsThisTurn = 0

	def removeSurrenderedParticipants(self, turnNum):

		for p in self.participantList:
			if (p.isAlive 
					and self.getGesture(p.ID, turnNum, 1) == 'P' 
					and self.getGesture(p.ID, turnNum, 2) == 'P'):
					#and self.getLastGestureLH(p.ID) == 'P' 
					#and self.getLastGestureRH(p.ID) == 'P'):
				p.isAlive = 0
				self.addLogEntry(p.ID, 11, 'resultActorSurrenders', name = p.name)

	def attackAction(self, a, d, ignoreVisibility = 0, ignoreShields = 0): #attacker,defender

		if ignoreShields == 0 and a.affectedByParalysis():
			self.addLogEntry(a.ID, 8, 'effectParalysis2', targetname = a.name)
			return
		if ignoreShields == 0 and a.affectedByAmnesia():
			self.addLogEntry(a.ID, 8, 'effectAmnesia2', targetname = a.name)
			return
		if ignoreShields == 0 and a.affectedByFear():
			self.addLogEntry(a.ID, 8, 'effectFear2', targetname = a.name)
			return
		if ignoreShields == 0 and a.affectedByMaladroitness():
			self.addLogEntry(a.ID, 8, 'effectMaladroitness2', targetname = a.name)
			return

		if ignoreVisibility == 0 and a.affectedByBlindness():
			self.addLogEntry(a.ID, 10, 'attackMissesBlindness', 
								name = a.name, 
								attackname = d.name)
			return
		if ignoreVisibility == 0 and d.affectedByInvisibility():
			self.addLogEntry(a.ID, 10, 'attackMissesInvisibility', 
								name = a.name, 
								attackname = d.name)
			return

		if a.attackType == 'Fire':
			if ignoreShields == 0 and d.affectedByResistHeat():
				self.addLogEntry(a.ID, 7, 'effectResistHeat', name = d.name)
			elif ignoreShields == 0 and d.affectedByPShield():
				self.addLogEntry(a.ID, 10, 'effectShieldFromElemental', 
									attackname = d.name, name = a.name)
			else:	
				d.decreaseHP(a.attackDamage)
				self.addLogEntry(a.ID, 9, 'damagedByFireElem', 
									attackname = d.name, damage = a.attackDamage)
		elif a.attackType == 'Ice': 
			if ignoreShields == 0 and d.affectedByResistCold():
				self.addLogEntry(a.ID, 7, 'effectResistCold', name = d.name)
			elif ignoreShields == 0 and d.affectedByPShield():
				self.addLogEntry(a.ID, 10, 'effectShieldFromElemental', 
									attackname = d.name, name = a.name)
			else:	
				d.decreaseHP(a.attackDamage)
				self.addLogEntry(a.ID, 9, 'damagedByIceElem', 
									attackname = d.name, damage = a.attackDamage)
		elif a.attackType == 'Physical': 
			# if a is a timestopped monster, then it deals damage anyways
			# if a is a timestopped participant, then we should check d.affectedByPShield(1, 0) - shield but not protection
			# if a is a regular participant, then we should check d.affectedByPShield(1, 1) or simply d.affectedByPShield()
			if (ignoreShields == 1 and a.type == 2
				or ignoreShields == 1 and a.type == 1 and d.affectedByPShield(1, 0) == 0
				or d.affectedByPShield() == 0):
				d.decreaseHP(a.attackDamage)
				self.addLogEntry(a.ID, 9, 'damagedByMonster', name = a.name,
									attackname = d.name, damage = a.attackDamage)
			else:	
				self.addLogEntry(a.ID, 10, 'effectShieldFromMonster', 
									name = a.name, attackname = d.name)

	def checkStabs(self, matchOrders):

		for p in self.participantList:
			if p.isAlive:
				gLH = self.getGesture(p.ID, self.currentTurn, 1)
				gRH = self.getGesture(p.ID, self.currentTurn, 2)
				#gLH = self.getLastGestureLH(p.ID)
				#gRH = self.getLastGestureRH(p.ID)

				playerOrders = matchOrders.searchOrders(self.matchID, 
									self.currentTurn, p.ID)
				attackID = 0
				stabHandName=''
				if gRH == '>':
					attackID = playerOrders.orderTargetRH
					stabHandName = self.getTextStingsByCode('nameRightHand')
				elif gLH == '>':
					attackID = playerOrders.orderTargetLH
					stabHandName = self.getTextStingsByCode('nameLeftHand')
				else:
					continue

				if attackID == -1:
					#attackID = random.choice(self.getListOfOpponentsIDs(p.ID))
					attackID = self.getRandomOpponentID(p.ID)
	
				if attackID > 0:
					target=self.getParticipantByID(attackID)
					if target is None:
						target=self.getMonsterByID(attackID)
					if target is None:
						target=self.getMonsterByTurnAndHand(self.currentTurn, attackID)
					if target is None:
						attackID = 0					

				if stabHandName:
					if self.isCurrentTurnTimestopped():
						ignoreVisibility = 1
						ignoreShields = 1
					else:
						ignoreVisibility = 0
						ignoreShields = 0

					if attackID > 0:
						self.attackAction(p, target, ignoreVisibility, ignoreShields)
					else:
						self.addLogEntry(p.ID, 10, 'stabMissesNobody', 
												name = p.name)

	def attackPhase(self, phaseType):

		# Skip attack phase entirely if turn is for timestopped or hasted participants
		# Note that a monster summoned during timestopped turn would not attack as well. This is also how it works in RB
		if self.isCurrentTurnHasted() or self.isCurrentTurnTimestopped():
			return

		for m in self.monsterList:
			if m.isAlive and (phaseType == 1 
							or (phaseType == 2 and m.affectedByHaste())
							or (phaseType == 3 and m.affectedByTimeStop())):

				if m.attacksAll:

					ignoreVisibility = 1
					if phaseType == 1:
						if m.monsterType == 5:
							self.addLogEntry(m.ID, 9, 'attackFireElem')
						elif m.monsterType == 6:
							self.addLogEntry(m.ID, 9, 'attackIceElem')
						ignoreShields = 0
					elif phaseType == 2:
						if m.monsterType == 5:
							self.addLogEntry(m.ID, 9, 'attackFireElemHasted')
						elif m.monsterType == 6:
							self.addLogEntry(m.ID, 9, 'attackIceElemHasted')
						ignoreShields = 0
					elif phaseType == 3:
						if m.monsterType == 5:
							self.addLogEntry(m.ID, 9, 'attackFireElemTimestopped')
						elif m.monsterType == 6:
							self.addLogEntry(m.ID, 9, 'attackIceElemTimestopped')
						ignoreShields = 1
					for p in self.participantList:
						if p.isAlive:
							self.attackAction(m, p, ignoreVisibility, ignoreShields)
					for mm in self.monsterList:
						if mm.isAlive and m.ID != mm.ID:
							self.attackAction(m, mm, ignoreVisibility, ignoreShields)

				else:
					if m.attackID > 0:
						target=self.getParticipantByID(m.attackID)
						if target is None:
							target=self.getMonsterByID(m.attackID)
						if target is None:
							target=self.getMonsterByTurnAndHand(currentTurn, m.attackID)
						if target is None:
							m.attackID = 0
					
					if phaseType == 1:
						ignoreVisibility = 0
						ignoreShields = 0
					elif phaseType == 2:
						self.addLogEntry(m.ID, 9, 'attackMonsterHasted', 
												name = m.name)
						ignoreVisibility = 0
						ignoreShields = 0
					elif phaseType == 3:
						self.addLogEntry(m.ID, 9, 'attackMonsterTimestopped', 
												name = m.name)
						ignoreVisibility = 1
						ignoreShields = 1

					if m.attackID > 0:
						self.attackAction(m, target, ignoreVisibility, ignoreShields)
					else:
						self.addLogEntry(m.ID, 10, 'attackMissesNobody', 
												name = m.name)
