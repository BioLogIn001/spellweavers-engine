import random


class MatchData:

	def __init__(self, matchID):
		self.matchID = matchID
		self.matchStatus = 0  # 0 - ongoing, 1 - ended
		self.currentTurn = 0

		self.participantList = []
		self.monsterList = []
		self.matchGestures = {}
		self.matchLog = []
		self.textStrings = {}
		self.matchMonsterNames = {}
		self.matchMonsterClasses = {}

	def addGestures(self, participantID, turnNum, gestureLH, gestureRH):

		g = {
				'gLH': gestureLH,
				'gRH': gestureRH,
		}

		if participantID not in self.matchGestures:
			self.matchGestures.update({participantID: {}})
		self.matchGestures[participantID].update({turnNum: g})

	def initTextStrings(self, currentTextStrings):

		self.textStrings = currentTextStrings

	# GET functions

	def getMatchStatus(self):

		return self.matchStatus

	def getPronouns(self, gender = -1):

		if gender == -1:
			gender = random.choice([0,1,2])
		if gender == 0:
			pronounA = self.getTextStingsByCode('pronounThey')
			pronounB = self.getTextStingsByCode('pronounThem')
			pronounC = self.getTextStingsByCode('pronounTheir')
		elif gender == 1:
			pronounA = self.getTextStingsByCode('pronounShe')
			pronounB = self.getTextStingsByCode('pronounHer')
			pronounC = self.getTextStingsByCode('pronounHers')
		elif gender == 2:
			pronounA = self.getTextStingsByCode('pronounHe')
			pronounB = self.getTextStingsByCode('pronounHim')
			pronounC = self.getTextStingsByCode('pronounHis')

		return (pronounA, pronounB, pronounC)
	
	def getTextStingsByCode(self, code):

		if code in self.textStrings:
			return self.textStrings[code]
		else:
			# Debug
			#raise NameError('Missing Loc String '+code+'!')
			return ''
	
	def getGestureLast(self, participantID, hand):

		g = ''
		turnPrev = 0
		for turnNum in self.matchGestures[participantID]:
			if turnNum > turnPrev:
				if hand == 1:
					g = self.matchGestures[participantID][turnNum]['gLH']
				elif hand == 2:
					g = self.matchGestures[participantID][turnNum]['gRH']
				turnPrev = turnNum

		#g = self.getGesture(participantID, self.currentTurn, hand) 
		return g

	def getGesture(self, participantID, turnNum, hand):

		g = ''
		if ((participantID in self.matchGestures) 
				and (turnNum in self.matchGestures[participantID])):
			if hand == 1:
				g = self.matchGestures[participantID][turnNum]['gLH']
			elif hand == 2:
				g = self.matchGestures[participantID][turnNum]['gRH']
		return g

	def getGestureHistory(self, participantID, hand, spaced = 0):

		g = ''
		if participantID in self.matchGestures:
			#for turnNum in self.matchGestures[participantID]:
			for turnNum in range(1,self.currentTurn + 1):
				if turnNum in self.matchGestures[participantID]:
					if hand == 1:
						g += self.matchGestures[participantID][turnNum]['gLH']
					elif hand == 2:
						g += self.matchGestures[participantID][turnNum]['gRH']
				elif spaced==1:
					g += ' '
		return g

	def getNextParticipantID(self):

		return len(self.participantList) + 1

	def getNextMonsterID(self):

		return self.monsterIDOffset + len(self.monsterList) + 1

	def getActorByID(self, ID, searchAliveOnly=1):

		target = None
		if ID in self.getListOfParticipantsIDs(searchAliveOnly):
			target = self.getParticipantByID(ID)
		elif ID in self.getListOfMonstersIDs(searchAliveOnly):
			target = self.getMonsterByID(ID)
		elif ID in self.getListOfParticipantsHandsIDs(searchAliveOnly):
			target = self.getMonsterByTurnAndHand(self.currentTurn, ID)
		return target

	def getListOfTargetsIDs(self, searchAliveOnly = 1):

		return (self.getListOfParticipantsIDs(searchAliveOnly) 
				+ self.getListOfParticipantsHandsIDs(searchAliveOnly) 
				+ self.getListOfMonstersIDs(searchAliveOnly))

	def getParticipantByID(self, ID, searchAliveOnly = 1):
		
		for p in self.participantList:
			if p.ID == ID:
				if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
					return p
				else:
					break
	
	def getListOfParticipantsIDs(self, searchAliveOnly = 1):
		
		l = []
		for p in self.participantList:
			if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
				l.append(p.ID)
		return l

	def getListOfOpponentsIDs(self, participantID, searchAliveOnly = 1):
		
		p = self.getParticipantByID(participantID)
		teamID = p.teamID
		l = []
		for p in self.participantList:
			if p.teamID != teamID:
				if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
					l.append(p.ID)
		return l

	def getListOfParticipantsHandsIDs(self, searchAliveOnly = 1):

		l = []
		for p in self.participantList:
			if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
				l.append(p.LHID)
				l.append(p.RHID)
		return l

	def getMonsterByID(self, ID, searchAliveOnly = 1):

		for m in self.monsterList:
			if m.ID == ID:
				if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
					return m
				else:
					break

	def getListOfMonstersByType(self, type, searchAliveOnly = 1):

		l = []
		for m in self.monsterList:
			if m.monsterType == type:
				if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
					l.append(m.ID)
		return l

	def getMonsterByTurnAndHand(self, turn, handID, searchAliveOnly = 1):

		for m in self.monsterList:
			if (m.summonerHandID == handID) and (m.summonTurn == turn):
				if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
					return m
				else:
					break

	def getListOfMonstersIDs(self, searchAliveOnly = 1):

		l=[]
		for m in self.monsterList:
			if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
				l.append(m.ID)
		return l

	def getCountNamedMonsters(self, monsterType):

		c = 0
		for m in self.monsterList:
			if m.monsterType == monsterType and m.name > '':
				c += 1
		return c

	def getNewMonsterName(self, monsterType):

		monsterName = ''
		if monsterType in [1,2,3,4]:
			count = self.getCountNamedMonsters(monsterType)
			size = len(self.matchMonsterNames[monsterType])
			monsterName = (self.getTextStingsByCode('nameMonsterExtra') * (count//size) 
							+ self.matchMonsterNames[monsterType][count%size] 
							+ ' ' + self.matchMonsterClasses[monsterType])
		elif monsterType in [5,6]:
			monsterName = self.matchMonsterNames[monsterType][0]

		return monsterName

	def getRandomOpponentID(self, pID):

		return random.choice(self.getListOfOpponentsIDs(pID))

	# SET functions

	def setMatchStatus(self, status):

		self.matchStatus = status

	def setCurrentTurn(self, turn):

		self.currentTurn = turn

	def setDestroyNowByID(self, ID):

		for m in self.monsterList:
			if m.isAlive and (m.ID == ID):
				m.isAlive = 0
				break

	def setDestroyBeforeAttackByID(self, ID):

		if ID in self.getListOfMonstersIDs():
			m = self.getMonsterByID(ID)
			m.setDestroyBeforeAttack()
		elif ID in self.getListOfParticipantsHandsIDs():
			m = self.getMonsterByTurnAndHand(self.currentTurn, ID)
			m.setDestroyBeforeAttack()

	def setDestroyEOTByID(self, ID):

		for pID in self.getListOfParticipantsIDs():
			if pID == ID:
				p = self.getParticipantByID(pID)
				p.setDestroyEOT()
				break

		for mID in self.getListOfMonstersIDs():
			if mID == ID:
				m = self.getMonsterByID(mID)
				m.setDestroyEOT()
				break

		for hID in self.getListOfParticipantsHandsIDs():
			if hID == ID:
				m = self.getMonsterByTurnAndHand(self.currentTurn, hID)
				m.setDestroyEOT()
				break

	def setGestures(self, participantID, turnNum, gLH, gRH):

		g = {
				'gLH': gLH,
				'gRH': gRH,
		}

		self.matchGestures[participantID].update({turnNum: g})

	def checkEOTMatchEnd(self):
		
		l = [0] * 9 # max 8 teams, l[0] is for padding
		for p in self.participantList:
			if p.isAlive:
				l[p.teamID] = 1
		
		if sum(l) == 1:

			teamWon = 0
			for i in range(len(l)):
				if l[i] == 1:
					teamWon = i
					break

			names = []
			if teamWon:
				for p in self.participantList:
					if p.teamID == teamWon:
						names.append(p.name)
			
			if len(names) == 1:
				namestr = names[0]
				self.addLogEntry(p.ID, 12, 'resultActorVictorious', name = namestr)
			else:
				namestr = ', '.join(names[0:-1:1]) + ' & ' +  names[-1]
				self.addLogEntry(p.ID, 12, 'resultTeamVictorious', name = namestr)
			self.setMatchStatus(1)

		elif sum(l) == 0:

			self.addLogEntry(p.ID, 12, 'resultDraw')
			self.setMatchStatus(1)

	def giveSingleAttackOrder(self, m, attackID):

		target = None
		searchAliveOnly = 1
		attackIDprev = m.attackID
		orderCounted = 0 
		# If there are no orders this turn
		if attackID == -1:
			# if there are no orders from previous turn as well
			# choose random opponent as a target.
			if attackIDprev == -1:
				#attackID = random.choice(self.getListOfOpponentsIDs(m.controllerID))
				attackID = self.getRandomOpponentID(m.controllerID)
				target = self.getParticipantByID(attackID)
			# else take orders from previous turn.
			else: 
				attackID = attackIDprev
				target = self.getParticipantByID(attackID)
		# else (if there are orders this turn)
		else:
			# Try to find requested target among valid targets
			if attackID == 0:
				orderCounted = 1
			elif attackID in self.getListOfMonstersIDs(searchAliveOnly):
				target = self.getMonsterByID(attackID)
				orderCounted = 1
			elif attackID in self.getListOfParticipantsHandsIDs(searchAliveOnly):
				target = self.getMonsterByTurnAndHand(self.currentTurn, attackID)
				attackID = target.ID
				orderCounted = 1
			elif attackID in self.getListOfParticipantsIDs(searchAliveOnly):
				target = self.getParticipantByID(attackID)
				orderCounted = 1
			# If target not found, redirect to nobody
			else:
				attackID = 0
		# save updated target
		m.attackID = attackID
		
		# print report if a valid order was given
		if orderCounted:
			if target is None:
				targetname = self.getTextStingsByCode('nameNobody')
			else:
				targetname = target.name
			controller = self.getParticipantByID(m.controllerID)
			self.addLogEntry(controller.ID, 6, 'attackOrder', 
								name = controller.name, 
								targetname = m.name, 
								attackname = targetname)

	def giveAttackOrders(self, matchOrders):

		searchAliveOnly = 1
		# checking all attack orders
		#for participantID in playerOrders:
		for participantID in self.getListOfParticipantsIDsActiveThisTurn():
			playerOrders = matchOrders.searchOrders(self.matchID, 
									self.currentTurn, participantID)
			if playerOrders.attackOrders:
				for ID in playerOrders.attackOrders:
					# trying to locate the object this order belongs to among monsters
					if ID in self.getListOfMonstersIDs(searchAliveOnly):
						m = self.getMonsterByID(ID)
					# trying to locate the object this order belongs to among new summons
					elif ID in self.getListOfParticipantsHandsIDs(searchAliveOnly):
						m = self.getMonsterByTurnAndHand(self.currentTurn, ID)
					# if object found, check check if order source is correct
					# monsters won't listen anyone other than their controller
					if m and (m.controllerID == participantID):
						attackID = playerOrders.attackOrders[ID]
						self.giveSingleAttackOrder(m, attackID)

	#TODO check code for addLogEntry(0 and consider implications for visibility
	def addLogEntry(self, actorID, strType, strCode, name='', pronoun = '', 
						targetname='', spellname='', attackname='', 
						damage='', handname=''):
		
		newLogID = len(self.matchLog)
		logEntry = {'logID': newLogID, 'matchID': self.matchID, 
					'turnNum': self.currentTurn, 'actorID': actorID, 
					'strType': strType, 'strCode': strCode, 
					'name': name, 'pronoun': pronoun, 'targetname': targetname, 
					'spellname': spellname, 'attackname': attackname, 
					'damage': damage, 'handname': handname
		}
		self.matchLog.append(logEntry)

	# OUTPUT functions

	def printMatchActorsStatus(self):

		# TODO this should be modified to account for gestures visibility
		for p in self.participantList:
			if p.isAlive in [0,1]:
				p.printParticipantStatus()
				tstr = ''
				for i in range(0, self.currentTurn + 1):
					tstr += str(i % 10)
				print('TURN:' + tstr)
				print('  LH:B' + self.getGestureHistory(p.ID, 1, 1))
				print('  RH:B' + self.getGestureHistory(p.ID, 2, 1))
				#print('  LH:B' + self.matchGestures[p.ID]['gesturesLH'])
				#print('  RH:B' + self.matchGestures[p.ID]['gesturesRH'])
		for m in self.monsterList:
			if m.isAlive:
				controller = self.getParticipantByID(m.controllerID, 0)
				controllerName = controller.name
				attackTarget = self.getActorByID(m.attackID)
				if attackTarget:
					attackTargetName = attackTarget.name
				else:
					attackTargetName = self.getTextStingsByCode('nameNobody')
				m.printMonsterStatus(controllerName, attackTargetName)

	def printLogEntry(self, logID):
		
		logEntry = self.matchLog[logID]

		if self.getTextStingsByCode(logEntry['strCode']):
			strf = self.getTextStingsByCode(logEntry['strCode']).format(name = logEntry['name'], 
													pronoun = logEntry['pronoun'],
													targetname = logEntry['targetname'],
													spellname = logEntry['spellname'],
													attackname = logEntry['attackname'],
													damage = logEntry['damage'],
													handname = logEntry['handname'])
			#TODO style with logEntry[strType]
			print(strf)
		else:
			#dprint(logEntry)
			pass

	def printLogEntriesByTurn(self, turnNum):
		
		# TODO this should be modified to account for player visibility
		for l in self.matchLog:
			if l['turnNum'] == turnNum:
				self.printLogEntry(l['logID'])

		print(' ')
