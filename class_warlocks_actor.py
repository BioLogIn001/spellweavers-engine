from class_actor import Actor
import random
from functions_output import *

class WarlocksActor(Actor):
	'''Expands Actor class with Ravenblack's Warlocks-specific statuses.
	'''

	def __init__(self, actorType, name, HP, maxHP):
		
		Actor.__init__(self, actorType, name, HP, maxHP)
		self.initStatuses()

	def initStatuses(self):

		self.statuses = {
		'PShield': 0, 
		'Protection': 0,
		'MShield': 0,
		'MagicMirror': 0,
		'Haste': 0,
		'TimeStop': 0,
		'ResistHeat': 0,
		'ResistCold': 0,
		
		'Paralysis': 0,
		'Amnesia': 0,
		'Fear': 0,
		'Maladroitness': 0,
		'CharmPerson': 0,
		#'CharmMonster': 0,
		'AntiSpell': 0,
		
		'Disease': 0,
		'Poison': 0,
		'Blindness': 0,
		'Invisibility': 0,
		'Permanency': 0,
		'DelayEffect': 0
		}

		self.statusesNext = {
		'Haste': 0,
		'TimeStop': 0,
		
		'Paralysis': 0,
		'Amnesia': 0,
		'Fear': 0,
		'Maladroitness': 0,
		'CharmPerson': 0,
		
		'Disease': 0,
		'Poison': 0,
		'Blindness': 0,
		'Invisibility': 0,
		'Permanency': 0,
		'DelayEffect': 0
		}

		self.stateMindSpellsThisTurn = 0
		self.paralyzedByIDNext = 0
		self.paralyzedByID = 0
		self.paralyzedByIDPrev = 0		
		self.paralyzedHandID = 0
		self.paralyzedHandIDPrev = 0
		self.charmedByID = 0
		self.charmedByIDNext = 0
		self.charmedHandID = 0
		self.stateFireStormsThisTurn = 0
		self.stateIceStormsThisTurn = 0

	def decreaseStatus(self, statusName):

		if statusName in self.statuses:
			if self.statuses[statusName] != 9999 and self.statuses[statusName] > 0:
				self.statuses[statusName] -= 1

	def removeEnchantments(self):

		self.statuses['Haste'] = 0
		self.statuses['TimeStop'] = 0
		self.statuses['Protection'] = 0		
		self.statuses['ResistHeat'] = 0
		self.statuses['ResistCold'] = 0

		self.statuses['Paralysis'] = 0
		self.statuses['Amnesia'] = 0
		self.statuses['Fear'] = 0
		self.statuses['Maladroitness'] = 0
		self.statuses['CharmPerson'] = 0

		self.statuses['Disease'] = 0
		self.statuses['Poison'] = 0
		self.statuses['Blindness'] = 0
		self.statuses['Invisibility'] = 0
		self.statuses['Permanency'] = 0
		self.statuses['DelayEffect'] = 0

		self.statusesNext['Haste'] = 0
		self.statusesNext['TimeStop'] = 0

		self.statusesNext['Paralysis'] = 0
		self.statusesNext['Amnesia'] = 0
		self.statusesNext['Fear'] = 0
		self.statusesNext['Maladroitness'] = 0
		self.statusesNext['CharmPerson'] = 0

		self.statusesNext['Disease'] = 0
		self.statusesNext['Poison'] = 0
		self.statusesNext['Blindness'] = 0
		self.statusesNext['Invisibility'] = 0
		self.statusesNext['Permanency'] = 0
		self.statusesNext['DelayEffect'] = 0

		self.stateMindSpellsThisTurn = 0
		self.paralyzedByIDNext = 0
		self.charmedByIDNext = 0

	def removeMindSpellEffects(self):

		self.statuses['Paralysis'] = 0
		self.statuses['Amnesia'] = 0
		self.statuses['Fear'] = 0
		self.statuses['Maladroitness'] = 0
		self.statuses['CharmPerson'] = 0
		#self.statuses['CharmMonster'] = 0

		self.statusesNext['Paralysis'] = 0
		self.statusesNext['Amnesia'] = 0
		self.statusesNext['Fear'] = 0
		self.statusesNext['Maladroitness'] = 0
		self.statusesNext['CharmPerson'] = 0

		self.stateMindSpellsThisTurn = 0
		self.paralyzedByIDNext = 0
		self.charmedByIDNext = 0

	def affectedByPermanentMindspell(self):

		if (self.statuses['Paralysis'] == 9999 
			or self.statuses['Amnesia'] == 9999 
			or self.statuses['Fear'] == 9999 
			or self.statuses['Maladroitness'] == 9999 
			or self.statuses['CharmPerson'] == 9999):
			return 1
		return 0

	def affectedByBlindness(self):

		if self.statuses['Blindness'] in [1, 2, 3, 9999]:
			return 1
		else:
			return 0

	def affectedByInvisibility(self):

		if self.statuses['Invisibility'] in [1, 2, 3, 9999]:
			return 1
		else:
			return 0

	def affectedByHaste(self):

		if self.statuses['Haste'] in [1, 2, 3, 9999]:
			return 1
		else:
			return 0

	def affectedByTimeStop(self):

		if self.statuses['TimeStop'] in [1]:
			return 1
		else:
			return 0

	def affectedByParalysis(self):

		if self.statuses['Paralysis'] in [1, 9999]:
			return 1
		else:
			return 0

	def affectedByFear(self):

		if self.statuses['Fear'] in [1, 9999]:
			return 1
		else:
			return 0

	def affectedByAmnesia(self):

		if self.statuses['Amnesia'] in [1, 9999]:
			return 1
		else:
			return 0

	def affectedByMaladroitness(self):

		if self.statuses['Maladroitness'] in [1, 9999]:
			return 1
		else:
			return 0

	def affectedByCharmPerson(self):

		if self.statuses['CharmPerson'] in [1, 9999]:
			return 1
		else:
			return 0

	def affectedByResistHeat(self):

		if self.statuses['ResistHeat'] in [9999]:
			return 1
		else:
			return 0

	def affectedByResistCold(self):

		if self.statuses['ResistCold'] in [9999]:
			return 1
		else:
			return 0

	# TODO we are inconsistent and use both checkPShield and ignoreShields - this really should be unified
	def affectedByPShield(self, checkPShield = 1, checkProtection = 1):

		if checkPShield == 1 and self.statuses['PShield'] in [1]:
			return 1
		elif checkProtection == 1 and self.statuses['Protection'] in [1, 2, 3, 9999]:
			return self.statuses['Protection']
		else:
			return 0

	def affectedByMShield(self):

		if self.statuses['MShield'] in [1]:
			return 1
		else:
			return 0

	def affectedByMMirror(self):

		if self.statuses['MagicMirror'] in [1]:
			return 1
		else:
			return 0

	def affectedByPermanency(self):

		if self.statuses['Permanency'] in [1, 2, 3, 9999]:
			return 1
		else:
			return 0

	def affectedByDelayEffect(self):

		if self.statuses['DelayEffect'] in [1, 2, 3, 9999]:
			return 1
		else:
			return 0

	def affectedByDisease(self):

		if self.statuses['Disease'] in [1, 2, 3, 4, 5, 6, 7]:
			return 1
		else:
			return 0

	def affectedByPoison(self):

		if self.statuses['Poison'] in [1, 2, 3, 4, 5, 6, 7]:
			return 1
		else:
			return 0

class WarlocksParticipant(WarlocksActor):
	'''Expands WarlocksActor class with functions specific to participants.
	'''

	def __init__(self,playerID,playerName,teamID):
		
		participantStartingHP = 15
		participantMaxHP = 16
		actorType = 1 # participant		
		WarlocksActor.__init__(self, actorType, playerName, 
								participantStartingHP, participantMaxHP)

		self.playerID = playerID
		self.teamID = teamID

		self.stateDelayedSpell = None

		self.stateStab = 0
		self.stateCastClapOfLightning = 0
		self.stateSurrender = 0
		self.destroyEOT = 0

		self.attackType = 'Physical'
		self.attackDamage = 1

		self.pronounA = ''
		self.pronounB = ''
		self.pronounC = ''

	def setHandIDs(self):
		# TODO customize offset  - have to move function down the stream though
		self.LHID = self.ID*10+1
		self.RHID = self.ID*10+2

	def getLHID(self):

		return self.LHID

	def getRHID(self):

		return self.RHID

	def setDestroyEOT(self):

		self.destroyEOT = 1

	def printParticipantStatus(self):

		statusStr=self.actorStatusReport()
		print(statusStr)
		

class WarlocksMonster(WarlocksActor):
	'''Expands WarlocksActor class with functions specific to monsters.
	'''

	def __init__(self, controllerID, monsterType, summonerID, 
					summonerHandID, summonTurn, pronounA, pronounB, pronounC):
		
		#TODO this kinda has to be moved, no sense storing it in each monster
		#but where? consider
		self.monsterTypes = {
1: {'startHP': 1, 'maxHP': 2, 'attackDamage': 1, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
2: {'startHP': 2, 'maxHP': 3, 'attackDamage': 2, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
3: {'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
4: {'startHP': 4, 'maxHP': 5, 'attackDamage': 4, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} },
5: {'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Fire', 'attacksAll': 1, 'initialStatuses' : {'ResistHeat': 9999}}, 
6: {'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Ice', 'attacksAll': 1, 'initialStatuses' : {'ResistCold': 9999}}
}
		if monsterType not in self.monsterTypes:
			return

		actorType = 2 # monster
		monsterName = ''#self.getNewMonsterName(monsterType)
		WarlocksActor.__init__(self, actorType, monsterName, 
							self.monsterTypes[monsterType]['startHP'], 
							self.monsterTypes[monsterType]['maxHP'])

		self.summonerID = summonerID
		self.summonerHandID = summonerHandID
		self.summonTurn = summonTurn
		self.controllerID = controllerID
		self.monsterType = monsterType
		self.attackID = 0
		self.attackDamage = self.monsterTypes[monsterType]['attackDamage']
		self.attackType = self.monsterTypes[monsterType]['attackType'] # Physical, Fire, Ice
		self.attacksAll = self.monsterTypes[monsterType]['attacksAll']

		self.destroyBeforeAttack = 0
		self.destroyEOT = 0

		self.pronounA = pronounA
		self.pronounB = pronounB
		self.pronounC = pronounC

		# This is to initialize monsters with pre-defined statuses, f.e. 
		# Fire Elems come with built-in Resist Heat
		if self.monsterTypes[monsterType]['initialStatuses']:
			for s in self.monsterTypes[monsterType]['initialStatuses']:
				self.statuses[s] = self.monsterTypes[monsterType]['initialStatuses'][s]

	def setName(self, name):

		self.name = name
	
	def setDestroyNow(self):

		self.isAlive = 0

	def setDestroyBeforeAttack(self):

		self.destroyBeforeAttack = 1

	def setDestroyEOT(self):

		self.destroyEOT = 1

	def printMonsterStatus(self, controllerName, attackTargetName):

		statusStr = self.actorStatusReport() 
		if self.monsterType in [1, 2, 3, 4]: 
			statusStr += (', Controlled by: ' + controllerName 
							+ ', attacking: ' + attackTargetName)
		print(statusStr)


class WarlocksMatchData:
	'''This class contains current match state, with some exceptions.
	- matchID and currentTurn are obvious.
	- participantList and monsterList contain all match actors, alive or dead.
	- matchGestures contain history of gestures for all players all hands.
	- matchLog contain history of all events happened
	- textStings contains all warlocks text strings in the current loc
	TODO Currently of all match info only matchOrders are not stored here (consider).
	TODO Consider split this into MatchData and WarlocksMatchData
	'''
	
	def __init__(self, matchID):
		self.matchID = matchID
		self.matchStatus = 0  # 0 - ongoing, 1 - ended
		self.currentTurn = 0
		self.currentTurnType = 1 # 1 - normal, 2 - hasted, 3 - timestopped
		self.prevTurnType = 1
		self.participantList = []
		self.monsterList = []
		#TODO consider moving monsterIDOffset to Warlocks settings?
		self.monsterIDOffset = 100
		self.matchGestures = {}
		self.matchLog = []
		self.textStrings = {}
		self.matchMonsterNames = {}
		self.matchMonsterClasses = {}

	# INIT and ADD functions

	def initActorsTmp(self, participants):

		for p in participants:
			pronouns = self.getPronouns(p['gender'])
			self.addParticipant(p['playerID'], p['playerName'], p['teamID'], 
									pronouns[0], pronouns[1], pronouns[2])

	def initMonsterNames(self, monsterNamesLoc, monsterClassesLoc):

		for monsterType in [1,2,3,4,5,6]:
			# We import localized names and then shuffle them using matchID
			# as a seed, so that for each match order or names is different,
			# but it is always the same if loading the same match data
			self.matchMonsterNames[monsterType] = monsterNamesLoc[monsterType]
			random.Random(self.matchID).shuffle(self.matchMonsterNames[monsterType])

		for monsterType in [1,2,3,4,5,6]:
			self.matchMonsterClasses[monsterType] = monsterClassesLoc[monsterType]

	def addGestures(self, participantID, turnNum, gestureLH, gestureRH):

		g = {
				'gLH': gestureLH,
				'gRH': gestureRH,
		}

		if participantID not in self.matchGestures:
			self.matchGestures.update({participantID: {}})
		self.matchGestures[participantID].update({turnNum: g})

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

	def addParticipant(self, playerID, playerName, teamID, 
							pronounA, pronounB, pronounC):

		newParticipant = WarlocksParticipant(playerID, playerName, teamID)
		newParticipant.setIDs(self.getNextParticipantID())
		newParticipant.setHandIDs()
		newParticipant.pronounA = pronounA
		newParticipant.pronounB = pronounB
		newParticipant.pronounC = pronounC
		self.participantList.append(newParticipant)

	'''
	def addMonster(self, controllerID, monsterType, 
					summonerID, summonerHandID, summonTurn, attackID):
		
		newMonster = WarlocksMonster(controllerID, monsterType, summonerID, 
									summonerHandID, summonTurn)
		newMonster.attackID = attackID
		newMonster.setIDs(self.getNextMonsterID())
		self.monsterList.append(newMonster)
	'''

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
			#TODO debug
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
	
	def setMatchStatus(self, status):

		self.matchStatus = status

	def setCurrentTurn(self, turn):

		self.currentTurn = turn

	def setCurrentTurnType(self):

		if self.getListOfParticipantsIDsTimestopped():
			self.currentTurnType = 3 # timestopped
		elif self.getListOfParticipantsIDsHasted():
			if self.prevTurnType == 2:
				self.currentTurnType = 1 # normal
			else:	
				self.currentTurnType = 2 # hasted
		else:
			self.currentTurnType = 1 # normal

	def setGestures(self, participantID, turnNum, gLH, gRH):

		g = {
				'gLH': gLH,
				'gRH': gRH,
		}

		self.matchGestures[participantID].update({turnNum: g})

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
				attackID = random.choice(self.getListOfOpponentsIDs(m.controllerID))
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
					attackID = random.choice(self.getListOfOpponentsIDs(p.ID))
	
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

	# OUTPUT functions

	def printMatchActorsStatus(self):

		for p in self.participantList:
			if p.isAlive in [0,1]:
				p.printParticipantStatus()
				tstr = ''
				for i in range(0, self.currentTurn + 1):
					tstr += str(i%10)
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
		
		for l in self.matchLog:
			if l['turnNum'] == turnNum:
				self.printLogEntry(l['logID'])
