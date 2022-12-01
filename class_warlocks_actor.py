from class_actor import Actor
import random
from functions_output import *
#TODo this should be passed through init of spellbook
from loc_warlocks_en import warlocksStringsEN

class WarlocksActor(Actor):
	def __init__(self,actorType,name,HP,maxHP):
		Actor.__init__(self,actorType,name,HP,maxHP)
		self.initStatuses()

	def initStatuses(self):

		self.statuses = {
		'PShield': 0, 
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
		'CharmMonster': 0,
		'AntiSpell': 0,
		
		'Disease': 0,
		'Poison': 0,
		'Blindness': 0,
		'Invisibility': 0,
		'Permanency': 0,
		'DelayEffect': 0
		}
		self.stateMindSpellsThisTurn = 0
		self.paralyzedByID = 0
		self.charmedByID = 0
		self.stateFireStormsThisTurn = 0
		self.stateIceStormsThisTurn = 0

	def removeEnchantments(self):

		self.statuses['Haste'] = 0
		self.statuses['TimeStop'] = 0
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

		self.stateMindSpellsThisTurn = 0
		self.paralyzedByID = 0
		self.charmedByID = 0

	def removeMindSpells(self):

		self.statuses['Paralysis'] = 0
		self.statuses['Amnesia'] = 0
		self.statuses['Fear'] = 0
		self.statuses['Maladroitness'] = 0
		self.statuses['CharmPerson'] = 0
		self.statuses['CharmMonster'] = 0

		self.stateMindSpellsThisTurn = 0
		self.paralyzedByID = 0
		self.charmedByID = 0

	def affectedByPermanentMindspell(self):

		if self.statuses['Paralysis']==9999 or self.statuses['Amnesia']==9999 or self.statuses['Fear']==9999 or self.statuses['Maladroitness']==9999 or self.statuses['CharmPerson']==9999:
			return 1
		return 0

class WarlocksParticipant(WarlocksActor):
	def __init__(self,playerID,playerName,teamID):
		
		participantStartingHP=15  #TODO move starting HP and max HP to separate settings?
		participantMaxHP=16
		actorType=1 # participant		
		WarlocksActor.__init__(self,actorType,playerName,participantStartingHP,participantMaxHP)

		self.playerID=playerID
		self.teamID=teamID

		self.stateDelayedSpell=0

		#self.paralyzedByID=0
		#self.charmedByID=0
		
		self.stateStab=0
		self.stateCastClapOfLightning=0
		self.stateSurrender=0
		self.destroyEOT=0

	def setHandIDs(self):
		#self.ID=participantID
		self.LHID=self.ID*10+1
		self.RHID=self.ID*10+2
		self.LHName='Left Hand'
		self.RHName='Right Hand'

	def setDestroyEOT(self):
		self.destroyEOT=1

	def printParticipantStatus(self):
		statusStr=self.actorStatusReport()
		print(statusStr)
		
class WarlocksMonster(WarlocksActor):
	def __init__(self,controllerID,monsterType,summonerID,summonerHandID,summonTurn):
		
		self.monsterTypes={
1: {'className': 'Goblin', 'startHP': 1, 'maxHP': 2, 'attackDamage': 1, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
2: {'className': 'Ogre', 'startHP': 2, 'maxHP': 3, 'attackDamage': 2, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
3: {'className': 'Troll', 'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} }, 
4: {'className': 'Giant', 'startHP': 4, 'maxHP': 5, 'attackDamage': 4, 'attackType': 'Physical', 'attacksAll': 0, 'initialStatuses' : {} },
5: {'className': 'Fire Elemental', 'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Fire', 'attacksAll': 1, 'initialStatuses' : {'ResistHeat': 9999}}, 
6: {'className': 'Ice Elemental', 'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Ice', 'attacksAll': 1, 'initialStatuses' : {'ResistCold': 9999}}
}
		if monsterType not in self.monsterTypes:
			return

		actorType=2 # monster
		monsterName=self.generateMonsterName(monsterType)
		WarlocksActor.__init__(self,actorType,monsterName,self.monsterTypes[monsterType]['startHP'],self.monsterTypes[monsterType]['maxHP'])

		self.summonerID=summonerID
		self.summonerHandID=summonerHandID
		self.summonTurn=summonTurn

		self.controllerID=controllerID
		self.monsterType=monsterType

		self.attackID=0
		self.attackDamage=self.monsterTypes[monsterType]['attackDamage']
		self.attackType=self.monsterTypes[monsterType]['attackType'] # Physical, Fire, Ice
		self.attacksAll=self.monsterTypes[monsterType]['attacksAll']

		self.destroyBeforeAttack=0
		self.destroyEOT=0

		if self.monsterTypes[monsterType]['initialStatuses']:
			for s in self.monsterTypes[monsterType]['initialStatuses']:
				self.statuses[s]=self.monsterTypes[monsterType]['initialStatuses'][s]

	def generateMonsterName(self,monsterType):

		#TODO ravenblack recycle names of the dead and adds prefix 'Very ' if namelist iteration is depleted
		#TODO decide on this implementation - should we somehow mark the names on the list and allocate free names only?
		monsterName=''
		monsterNames={
		1:['White','Yellow','Blue','Red','Green','Black','Brown'],
		2:['Azure','Ivory','Teal','Silver','Purple','Navy blue','Pea green'],
		3:['Gray','Orange','Maroon','Charcoal','Aquamarine','Coral','Fuchsia'],
		4:['Wheat','Lime','Crimson','Khaki','Hot pink','Magenta','Olden','Plum','Olive','Cyan']
		}
		if monsterType in [1,2,3,4]:
			monsterName = random.choice(monsterNames[monsterType]) + ' ' + self.monsterTypes[monsterType]['className'] #TODO
		elif monsterType in [5,6]:
			monsterName = self.monsterTypes[monsterType]['className']

		return monsterName

	def setDestroyNow(self):
		self.isAlive=0

	def setDestroyBeforeAttack(self):
		self.destroyBeforeAttack=1

	def setDestroyEOT(self):
		self.destroyEOT=1

	def printMonsterStatus(self,controllerName,attackTargetName):
		statusStr=self.actorStatusReport()+', Controlled by: '+controllerName+', attacking: '+attackTargetName
		print(statusStr)

class WarlocksMatchData:
	
	def __init__(self,matchID):
		self.matchID=matchID
		self.currentTurn=0
		self.participantList=[]
		self.monsterList=[]
		self.monsterIDOffset=100
		self.matchGestures={}

	def initActorsTmp(self,participants,monsters):
		for p in participants:
			self.addParticipant(p['playerID'], p['playerName'], p['teamID'])
		for m in monsters:
			self.addMonster(m['controllerID'], m['monsterType'], m['summonerID'], m['summonerHandID'], m['summonTurn'], m['attackID'])

	def initMatchGesturesTmp(self,matchGestures):
		#TODO separate gestures for each participant for each turn should be stored (not as string, not as part of orders)
		#now this is interesting - maybe it is better to store these things in orders, since we kinda want to preserve random choices like targets
		#so there should be func that builds strings of gestures respecting maxlength from the storage
		self.matchGestures=matchGestures

	def addMatchGesturesTmp(self,participantID,gestureLH,gestureRH):
		#TODO see previous function
		self.matchGestures[participantID]['gesturesLH']+=gestureLH
		self.matchGestures[participantID]['gesturesRH']+=gestureRH

	def setCurrentTurn(self,turn):
		self.currentTurn=turn

	def addLogEntry(self, actorID, strType, strCode, name='', targetname='', spellname='', attackname='', damage='', handname=''):
		
		if strCode not in warlocksStringsEN:
			return

		#save self.matchID,self.currentTurn,actorID
		strf=warlocksStringsEN[strCode].format(name=name,targetname=targetname,spellname=spellname,attackname=attackname,damage=damage,handname=handname)
		#style with strType
		print(strf)

	#TODO we can skip passing vars here - the data is in the class already
	def getGestureLogEntry(self,gestureLH,gestureRH):

		textLH=''
		textRH=''

		if gestureLH=='C' and gestureRH=='C':
			textLH='gestureC'
			return (textLH,textRH)

		match gestureLH:
			case '-':
				textLH='gestureN'
			case 'C':
				textLH='gestureC2'
			case 'D':
				textLH='gestureD'
			case 'F':
				textLH='gestureF'
			case 'P':
				textLH='gestureP'
			case 'S':
				textLH='gestureS'
			case 'W':
				textLH='gestureW'
			case '>':
				textLH='gestureT'

		match gestureRH:
			case '-':
				textRH='gestureN'
			case 'C':
				textRH='gestureC2'
			case 'D':
				textRH='gestureD'
			case 'F':
				textRH='gestureF'
			case 'P':
				textRH='gestureP'
			case 'S':
				textRH='gestureS'
			case 'W':
				textRH='gestureW'
			case '>':
				textRH='gestureT'

		return (textLH,textRH)

	def getNextParticipantID(self):
		return len(self.participantList)+1

	def addParticipant(self,playerID,playerName,teamID):
		newParticipant=WarlocksParticipant(playerID,playerName,teamID)
		if not newParticipant:
			return #TODO error participant not created
		#self.participantCount+=1
		newParticipant.setIDs(self.getNextParticipantID())
		newParticipant.setHandIDs()
		self.participantList.append(newParticipant)

	def getNextMonsterID(self):
		return self.monsterIDOffset+len(self.monsterList)+1

	def addMonster(self,controllerID,monsterType,summonerID,summonerHandID,summonTurn,attackID):
		newMonster=WarlocksMonster(controllerID,monsterType,summonerID,summonerHandID,summonTurn)
		if not newMonster:
			return #TODO error monster not created
		#self.monsterCount+=1
		newMonster.attackID=attackID
		newMonster.setIDs(self.getNextMonsterID())
		self.monsterList.append(newMonster)

	def getHandName(self,ID):
		for p in self.participantList:
			if p.LHID==ID:
				return p.LHName
			elif p.RHID==ID:
				return p.RHName

	def getParticipantByID(self,ID,searchAliveOnly=1):
		for p in self.participantList:
			if p.ID==ID:
				if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
					return p
				else:
					break
	
	def getListOfParticipantsIDs(self,searchAliveOnly=1):
		l=[]
		for p in self.participantList:
			if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
				l.append(p.ID)
		return l

	def getListOfOpponentsIDs(self,participantID,searchAliveOnly=1):
		p=self.getParticipantByID(participantID)
		teamID=p.teamID
		l=[]
		for p in self.participantList:
			if p.teamID!=teamID:
				if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
					l.append(p.ID)
		return l

	def getListOfParticipantsHandsIDs(self,searchAliveOnly=1):
		l=[]
		for p in self.participantList:
			if (not searchAliveOnly) or (searchAliveOnly and p.isAlive):
				l.append(p.LHID)
				l.append(p.RHID)
		return l

	def getMonsterByID(self,ID,searchAliveOnly=1):
		for m in self.monsterList:
			if m.ID==ID:
				if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
					return m
				else:
					break

	def getListOfMonstersByType(self,type,searchAliveOnly=1):
		l=[]
		for m in self.monsterList:
			if m.monsterType==type:
				if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
					l.append(m.ID)
		return l

	def getMonsterByTurnAndHand(self,turn,handID,searchAliveOnly=1):
		for m in self.monsterList:
			if m.summonerHandID==handID and m.summonTurn==turn:
				if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
					return m
				else:
					break

	def getListOfMonstersIDs(self,searchAliveOnly=1):
		l=[]
		for m in self.monsterList:
			if (not searchAliveOnly) or (searchAliveOnly and m.isAlive):
				l.append(m.ID)
		return l
	
	def setDestroyBeforeAttackByID(self,ID):
		for m in self.monsterList:
			if m.isAlive and m.ID==ID:
				m.setDestroyBeforeAttack()
				break

	def setDestroyEOTByID(self,ID):
		for m in self.monsterList:
			if m.isAlive and m.ID==ID:
				m.setDestroyEOT()
				break
	
	def getActorByID(self,ID,searchAliveOnly=1):
		target=0
		if ID in self.getListOfParticipantsIDs(searchAliveOnly):
			target=self.getParticipantByID(ID)
		elif ID in self.getListOfMonstersIDs(searchAliveOnly):
			target=self.getMonsterByID(ID)
		return target

	def getListOfTargetsIDs(self,searchAliveOnly=1):
		return self.getListOfParticipantsIDs(searchAliveOnly) + self.getListOfParticipantsHandsIDs(searchAliveOnly) + self.getListOfMonstersIDs(searchAliveOnly)

	def checksAfterCombat(self):

		for m in self.monsterList:
			if m.isAlive:
				if m.HP<=0:
					#matchMonsters.setDestroyEOTByID(m.ID)
					m.setDestroyEOT()
				else:
					for s in m.statuses:
						if m.statuses[s]!=9999:
							m.statuses[s]-=1

		for p in self.participantList:
			if p.isAlive and p.HP<=0:
				p.setDestroyEOT()

	def printMatchActorsStatus(self):
		for p in self.participantList:
			if p.isAlive:
				p.printParticipantStatus()
		for m in self.monsterList:
			if m.isAlive:
				controller=self.getParticipantByID(m.controllerID,0)
				controllerName=controller.name
				attackTarget=self.getParticipantByID(m.attackID)
				if attackTarget:
					attackTargetName=attackTarget.name
				else:
					attackTargetName='nobody'
				m.printMonsterStatus(controllerName,attackTargetName)
