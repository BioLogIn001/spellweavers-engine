from class_spell import SpellBook
from class_warlocks_actor import WarlocksMatchData
from class_warlocks_spellstack import WarlocksSpellStack
from functions_output import dprint

class WarlocksSpellBook(SpellBook):
	def __init__(self):

		title ="Ravenblack's Warlocks (ParaFC Maladroit)"
		spellDict = {'C': '.', 'D': '.', 'F': '.', 'P': '.', 'S': '.', 'W': '.', 'T': '.'}
		SpellBook.__init__(self, title, spellDict)

		gestures='CDFPSW>-'
		maxSpellLength = 8

		self.spellDefinitions = [
{'ID': 1,'name':"Dispel Magic",'patterns':["cDPW"],'defaultTarget':'self','duration':1,'funcName':'SpellDispelMagic'},
{'ID': 2,'name':"Counter Spell",'patterns':["WPP","WWS"],'defaultTarget':'self','duration':1,'funcName':'SpellCounterSpell'},
{'ID': 3,'name':"Magic Mirror",'patterns':["cw"],'defaultTarget':'self','duration':1,'funcName':'SpellMagicMirror'},
{'ID': 4,'name':"Summon Goblin",'patterns':["SFW"],'defaultTarget':'self','duration':1,'funcName':'SpellSummonGoblin'},
{'ID': 5,'name':"Summon Ogre",'patterns':["PSFW"],'defaultTarget':'self','duration':1,'funcName':'SpellSummonOgre'},
{'ID': 6,'name':"Summon Troll",'patterns':["FPSFW"],'defaultTarget':'self','duration':1,'funcName':'SpellSummonTroll'},
{'ID': 7,'name':"Summon Giant",'patterns':["WFPSFW"],'defaultTarget':'self','duration':1,'funcName':'SpellSummonGiant'},
{'ID': 8,'name':"Summon Fire Elemental",'patterns':["cWSSW"],'defaultTarget':'nobody','duration':1,'funcName':'SpellSummonFireElemental'},
{'ID': 9,'name':"Summon Ice Elemental",'patterns':["cSWWS"],'defaultTarget':'nobody','duration':1,'funcName':'SpellSummonIceElemental'},
{'ID':10,'name':"Haste",'patterns':["PWPWWc"],'defaultTarget':'self','duration':3,'funcName':'SpellHaste'},
{'ID':11,'name':"Time Stop",'patterns':["SPPc","SPPFD"],'defaultTarget':'self','duration':1,'funcName':'SpellTimeStop'},
{'ID':12,'name':"Protection",'patterns':["WWP"],'defaultTarget':'self','duration':3,'funcName':'SpellProtection'},
{'ID':13,'name':"Resist Heat",'patterns':["WWFP"],'defaultTarget':'self','duration':9999,'funcName':'SpellResistHeat'},
{'ID':14,'name':"Resist Cold",'patterns':["SSFP"],'defaultTarget':'self','duration':9999,'funcName':'SpellResistCold'},
{'ID':15,'name':"Paralysis",'patterns':["FFF"],'defaultTarget':'opponent','duration':1,'funcName':'SpellParalysis'},
{'ID':16,'name':"Amnesia",'patterns':["DPP"],'defaultTarget':'opponent','duration':1,'funcName':'SpellAmnesia'},
{'ID':17,'name':"Fear",'patterns':["SWD"],'defaultTarget':'opponent','duration':1,'funcName':'SpellFear'},
{'ID':18,'name':"Maladroitness",'patterns':["DSF"],'defaultTarget':'opponent','duration':1,'funcName':'SpellMaladroitness'},
{'ID':19,'name':"Charm Monster",'patterns':["PSDD"],'defaultTarget':'self','duration':1,'funcName':'SpellCharmMonster'},
{'ID':20,'name':"Charm Person",'patterns':["PSDF"],'defaultTarget':'opponent','duration':1,'funcName':'SpellCharmPerson'},
{'ID':21,'name':"Disease",'patterns':["DSFFFc"],'defaultTarget':'opponent','duration':6,'funcName':'SpellDisease'},
{'ID':22,'name':"Poison",'patterns':["DWWFWD"],'defaultTarget':'opponent','duration':6,'funcName':'SpellPoison'},
{'ID':23,'name':"Cure Light Wounds",'patterns':["DFW"],'defaultTarget':'self','duration':1,'funcName':'SpellCureLightWounds'},
{'ID':24,'name':"Cure Heavy Wounds",'patterns':["DFPW"],'defaultTarget':'self','duration':1,'funcName':'SpellCureHeavyWounds'},
{'ID':25,'name':"Anti-Spell",'patterns':["SPFP"],'defaultTarget':'opponent','duration':1,'funcName':'SpellAntiSpell'},
{'ID':26,'name':"Blindness",'patterns':["DFWFd","DWFFd"],'defaultTarget':'opponent','duration':3,'funcName':'SpellBlindness'},
{'ID':27,'name':"Invisibility",'patterns':["PPws"],'defaultTarget':'self','duration':3,'funcName':'SpellInvisibility'},
{'ID':28,'name':"Permanency",'patterns':["SPFPSDW"],'defaultTarget':'self','duration':3,'funcName':'SpellPermanency'},
{'ID':29,'name':"Delay Effect",'patterns':["DWSSSP"],'defaultTarget':'self','duration':3,'funcName':'SpellDelayEffect'},
{'ID':30,'name':"Remove Enchantment",'patterns':["PDWP"],'defaultTarget':'opponent','duration':1,'funcName':'SpellRemoveEnchantment'},
{'ID':31,'name':"Shield",'patterns':["P"],'defaultTarget':'self','duration':1,'funcName':'SpellShield'},
{'ID':32,'name':"Magic Missile",'patterns':["SD"],'defaultTarget':'self','duration':1,'funcName':'SpellMagicMissile'},
{'ID':33,'name':"Cause Light Wounds",'patterns':["WFP"],'defaultTarget':'opponent','duration':1,'funcName':'SpellCauseLightWounds'},
{'ID':34,'name':"Cause Heavy Wounds",'patterns':["WPFD"],'defaultTarget':'opponent','duration':1,'funcName':'SpellCauseHeavyWounds'},
{'ID':35,'name':"Fireball",'patterns':["FSSDD"],'defaultTarget':'opponent','duration':1,'funcName':'SpellFireball'},
{'ID':36,'name':"Lightning Bolt",'patterns':["DFFDD"],'defaultTarget':'opponent','duration':1,'funcName':'SpellLightningBolt'},
{'ID':37,'name':"Clap of Lightning",'patterns':["WDDc"],'defaultTarget':'opponent','duration':1,'funcName':'SpellClapOfLightning'},
{'ID':38,'name':"Finger of Death",'patterns':["PWPFSSSD"],'defaultTarget':'opponent','duration':1,'funcName':'SpellFingerOfDeath'},
{'ID':39,'name':"Fire Storm",'patterns':["SWWc"],'defaultTarget':'nobody','duration':1,'funcName':'SpellFireStorm'},
{'ID':40,'name':"Ice Storm",'patterns':["WSSc"],'defaultTarget':'nobody','duration':1,'funcName':'SpellIceStorm'}
]

#		stateBasedEffects = [
#[1,"Surrender",["p"],'self'],
#[2,"Stab",["T"],'opponent']
#]

		for spellDefinition in self.spellDefinitions:
			self.addSpell(spellDefinition)

	def effectParalysis(self,gesture):
		newGesture=''
		match gesture:
			case '-':
				newGesture='-'
			case 'C':
				newGesture='C'
			case 'D':
				newGesture='D'
			case 'F':
				newGesture='C'
			case 'P':
				newGesture='P'
			case 'S':
				newGesture='D'
			case 'W':
				newGesture='P'
			case '>':
				newGesture='>'
		return newGesture

	def effectFear(self,gesture):
		newGesture=''
		match gesture:
			case '-':
				newGesture='-'
			case 'C':
				newGesture='W'
			case 'D':
				newGesture='W'
			case 'F':
				newGesture='W'
			case 'P':
				newGesture='P'
			case 'S':
				newGesture='W'
			case 'W':
				newGesture='W'
			case '>':
				newGesture='>'
		return newGesture

	def determineGestures(self,ordersTurn,matchData):

		#determine gestures for each player, based on their orders and their statuses
		for participantID in ordersTurn:
			p=matchData.getParticipantByID(participantID)
			gestureLH=ordersTurn[participantID]['gestureLH']
			gestureRH=ordersTurn[participantID]['gestureRH']
			if p.statuses['Paralysis']>0:
				if ordersTurn[p.paralyzedByID]['paralyzeOrders'][p.LHID]:
					prevGesture=matchData.matchGestures[participantID]['gesturesLH'][-1]
					gestureLH=self.effectParalysis(prevGesture)
					#log(p.name+"'s left hand is paralyzed.")
					#consider which ID to submit - casters or targets - for future visibility purposes
					matchData.addLogEntry(p.ID,8,'effectParalysis1',name=p.name,handname='left')
				elif ordersTurn[p.paralyzedByID]['paralyzeOrders'][p.RHID]:
					prevGesture=matchData.matchGestures[participantID]['gesturesRH'][-1]
					gestureRH=self.effectParalysis(prevGesture)
					matchData.addLogEntry(p.ID,8,'effectParalysis1',name=p.name,handname='right')
					#log(p.name+"'s right hand is paralyzed.")
			if p.statuses['Amnesia']>0:
				gestureLH=matchData.matchGestures[participantID]['gesturesLH'][-1]
				gestureRH=matchData.matchGestures[participantID]['gesturesRH'][-1]
				matchData.addLogEntry(p.ID,8,'effectAmnesia1',name=p.name)
				#log(p.name+" forgets what he's doing, and makes the same gestures as last round!")
			if p.statuses['Fear']>0:
				gestureLH=self.effectFear(gestureLH)
				gestureRH=self.effectFear(gestureRH)
				matchData.addLogEntry(p.ID,8,'effectFear1',name=p.name)
				#log(p.name+" quakes in fear!")
			if p.statuses['Maladroitness']>0:
				gestureLH=gestureRH
				matchData.addLogEntry(p.ID,8,'effectMaladroitness1',name=p.name)
				#log(p.name+" is rendered maladroit!")
			if p.statuses['CharmPerson']>0:
				if ordersTurn[p.charmedByID]['charmOrders'][p.LHID]:
					gestureLH=ordersTurn[p.charmedByID]['charmOrders'][p.LHID]
					matchData.addLogEntry(p.ID,8,'effectCharmPerson1',name=p.name,handname='left')
					#log(p.name+" is charmed into making the wrong gesture with his left hand.")
				elif ordersTurn[p.charmedByID]['charmOrders'][p.RHID]:
					gestureRH=ordersTurn[p.charmedByID]['charmOrders'][p.RHID]
					matchData.addLogEntry(p.ID,8,'effectCharmPerson1',name=p.name,handname='right')
					#log(p.name+" is charmed into making the wrong gesture with his right hand.")
			gestureTexts=matchData.getGestureLogEntry(gestureLH,gestureRH)
			matchData.addLogEntry(p.ID,1,gestureTexts[0],name=p.name)
			#log(gestureTexts[0])
			if gestureTexts[1]:
				matchData.addLogEntry(p.ID,1,gestureTexts[1],name=p.name)
				#log(gestureTexts[1])
			matchData.addMatchGesturesTmp(participantID,gestureLH,gestureRH)
			#matchData.matchGestures[participantID]['gesturesLH']+=gestureLH
			#matchData.matchGestures[participantID]['gesturesRH']+=gestureRH

def destroyMonstersBeforeAttack(matchActors):

	for m in matchActors.monsterList:
		if m.isAlive and m.destroyBeforeAttack:
			m.isAlive=0
			matchData.addLogEntry(m.ID,11,'resultActorDies',name=m.name)

def checksEOT(matchActors,matchGestures):

	for m in matchActors.monsterList:
		if m.isAlive and m.destroyEOT:
			m.isAlive=0
			matchData.addLogEntry(m.ID,11,'resultActorDies',name=m.name)
			#log(m.name+' dies.')
	
	for p in matchActors.participantList:
		if p.isAlive and p.destroyEOT:
			p.isAlive=0
			matchData.addLogEntry(m.ID,11,'resultActorDies',name=p.name)
			#log(p.name+' dies.')

	l=matchActors.getListOfParticipantsIDs()
	if len(l)==1:
		p=matchActors.getParticipantByID(l[0])
		matchData.addLogEntry(p.ID,12,'resultActorVictorious',name=p.name)
		#log(p.name+' is victorious!')
		return
	elif len(l)==0:
		matchData.addLogEntry(p.ID,12,'resultDraw')
		#log('No Warlocks remaining. An ignominious end to a battle.')
		return

	for p in matchActors.participantList:
		if p.isAlive and matchGestures[p.ID]['gesturesLH'][-1]=='P' and matchGestures[p.ID]['gesturesRH'][-1]=='P':
			p.isAlive=0
			matchData.addLogEntry(p.ID,11,'resultActorSurrenders',name=p.name)
			#log(p.name+' surrenders.')

	l=matchActors.getListOfParticipantsIDs()
	if len(l)==1:
		p=matchActors.getParticipantByID(l[0])
		matchData.addLogEntry(p.ID,12,'resultActorVictorious',name=p.name)
		#log(p.name+' is victorious!')
		return
	elif len(l)==0:
		matchData.addLogEntry(p.ID,12,'resultDraw')
		#log('No Warlocks remaining. An ignominious end to a battle.')
		return

	for p in matchActors.participantList: #this will not trigger if the game has ended, which is not accurate, but whatever
		if p.isAlive and p.statuses['AntiSpell']:
			matchGestures[p.ID]['gesturesLH'][-1]=='-'
			matchGestures[p.ID]['gesturesRH'][-1]=='-'
			p.statuses['AntiSpell']=0
	
def giveAttackOrders(matchActors,playerOrders):

	for participantID in playerOrders:
		if playerOrders[participantID]['attackOrders']:
			for ID in playerOrders[participantID]['attackOrders']:
				#TODO rework
				if ID>100: #order to existing monster
					m=matchActors.getMonsterByID(ID)
				elif 10<ID<100: #order to a hand
					m=matchActors.getMonsterByTurnAndHand(currentTurn,ID)
				if m and m.controllerID==participantID:
					m.attackID=playerOrders[participantID]['attackOrders'][ID]
					controller=matchActors.getParticipantByID(m.controllerID)
					target=matchActors.getActorByID(m.attackID)
					matchData.addLogEntry(controller.ID,6,'attackOrder',name=controller.name, targetname=m.name, attackname=target.name)
					#log(controller.name+" orders " + m.name + " to attack " + target.name)

def attackAction(a, d): #attacker,defender

	if a.statuses['Paralysis']>0:
		matchData.addLogEntry(p.ID,8,'effectParalysis2',name=a.name)
		#log(a.name+" can't move to attack.")
		return
	if a.statuses['Amnesia']>0:
		matchData.addLogEntry(p.ID,8,'effectAmnesia2',name=a.name)
		#log(a.name+" forgets to attack anyone.")
		return
	if a.statuses['Fear']>0:
		matchData.addLogEntry(p.ID,8,'effectFear2',name=a.name)
		#log(a.name+" is too scared to attack.")
		return
	if a.statuses['Maladroitness']>0:
		matchData.addLogEntry(p.ID,8,'effectMaladroitness2',name=a.name)
		#log(a.name+" tries to attack, but trips on its feet.")
		return

	if a.attackType=='Fire': 
		if d.statuses['ResistHeat']>0:
			matchData.addLogEntry(p.ID,7,'effectResistFire',name=d.name)
			#log(d.name+" basks in the fiery heat.")
		elif d.statuses['PShield']>0:
			matchData.addLogEntry(p.ID,10,'effectShieldFromElemental',attackname=d.name,name=a.name)
			#log(d.name+"'s shield keeps the "+a.name+' at bay.')
		else:	
			d.decreaseHP(a.attackDamage)
			matchData.addLogEntry(p.ID,9,'damagedByFireElem',attackname=d.name,damage=a.attackDamage)
			#log(d.name+" is burnt for "+str(a.attackDamage)+" damage.")
	elif a.attackType=='Ice': 
		if d.statuses['ResistCold']>0:
			matchData.addLogEntry(p.ID,7,'effectResistIce',name=d.name)
			#log(d.name+" enjoys the icy chill.")
		elif d.statuses['PShield']>0:
			matchData.addLogEntry(p.ID,10,'effectShieldFromElemental',attackname=d.name,name=a.name)
			#log(d.name+"'s shield keeps the "+a.name+' at bay.')
		else:	
			d.decreaseHP(a.attackDamage)
			matchData.addLogEntry(p.ID,9,'damagedByIceElem',attackname=d.name,damage=a.attackDamage)
			#log(d.name+" is frozen for "+str(a.attackDamage)+" damage.")
	elif a.attackType=='Physical': 
		if d.statuses['PShield']>0:
			matchData.addLogEntry(a.ID,10,'effectShieldFromMonster',name=a.name,targetname=d.name)
			#log(a.name+" attacks "+d.name+', but is deflected by a shield.')
		else:	
			d.decreaseHP(a.attackDamage)
			#log(a.name+" attacks "+d.name+" for "+str(a.attackDamage)+" damage.")
			matchData.addLogEntry(a.ID,9,'damagedByMonster',name=a.name,targetname=d.name,damage=a.attackDamage)

def attackPhase(matchActors):

	for m in matchActors.monsterList:
		if m.isAlive:
			if m.attacksAll:
				for p in matchActors.participantList:
					if p.isAlive:
						attackAction(m,p)
				for mm in matchActors.monsterList:
					if mm.isAlive:
						attackAction(m,mm)
			elif m.attackID>0:
				target=matchActors.getParticipantByID(m.attackID)
				if not target:
					target=matchActors.getMonsterByID(m.attackID)
				if not target:
					target=matchActors.getMonsterByTurnAndHand(currentTurn,m.attackID)
				if not target:
					m.attackID=0
				if m.statuses['Blindness']>0:
					matchData.addLogEntry(m.ID,10,'attackMissesBlindness',name=m.name,attackname=target.name)
					#log(m.name+' attacks '+target.name+' but misses due to Blindness.')
				elif target.statuses['Invisibility']>0:
					matchData.addLogEntry(m.ID,10,'attackMissesInvisibility',name=m.name,attackname=target.name)
					#log(m.name+' attacks '+target.name+' but misses due to Invisibility.')
				else:
					attackAction(m,target)
			else:
				matchData.addLogEntry(m.ID,10,'attackMissesNobody',name=m.name)
				#log(m.name+' wanders around aimlessly.')

def tmpMakeTurn():

	matchSpellBook.determineGestures(ordersTurn,matchData)

	for participantID in ordersTurn:
		spellStack.matchSpellPattern(participantID,matchGestures,matchSpellBook.Spells)

	for participantID in ordersTurn:
		spellStack.selectSpellsForStack(ordersTurn[participantID],matchData,currentTurn)

	#check for surrenders
	for participantID in ordersTurn:
		if matchGestures[participantID]['gesturesLH'][-1]=='P' and matchGestures[participantID]['gesturesRH'][-1]=='P':
			p=matchActors.getParticipantByID(participantID)
			p.stateSurrender=1

	#check for casting stored spells
	if 'castStoredSpell' in ordersTurn[participantID]: #casting stored spell
		caster=matchActors.getParticipantByID(participantID)
		if caster.stateDelayedSpell:
			spellStack.putDelayedSpellOnStack(caster.stateDelayedSpell)

	#sort stack by priority = by ID
	spellStack.sortByID()

	#attemps to cast spells on stack
	spellStack.cast(matchSpellBook,matchData,currentTurn)

	#make pre-resolution checks - multiple mindspells, multiple elemental spells, etc
	spellStack.checksBeforeResolution(matchSpellBook,matchData)

	#resolve spells that were successfully cast
	spellStack.resolve(matchSpellBook,matchData,currentTurn)

	spellStack.checksAfterResolution(matchData)

	destroyMonstersBeforeAttack(matchData)

	giveAttackOrders(matchData,ordersTurn)

	attackPhase(matchData)

	#TODO add stabs to checksAfterCombat
	matchData.checksAfterCombat()

	checksEOT(matchData,matchGestures)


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
	'gesturesRH': 'DDDDDD',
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

spellStack=WarlocksSpellStack()

tmpMakeTurn()

print('Turn ',currentTurn,' ends.')
matchData.printMatchActorsStatus()
