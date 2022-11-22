from class_spell import SpellStack, SpellBook, searchSpellSetByID, searchSpellSetByLength
from class_actor import Actor
import random

class WarlocksSpellStack(SpellStack):
	def __init__(self):
		SpellStack.__init__(self)

	def resolve(self,currentSpellBook):

		for spell in self.stack:
			casterID=spell.casterID
			targetID=spell.targetID
			for d in currentSpellBook.spellDefinitions:
				if spell.ID==d[0]:
					funcName=getattr(currentSpellBook,d[4])
					funcName(spell)
					break

	def filter(self,filterIDs):

		newStack=[]
		for spell in self.stack:
			if spell.ID in filterIDs:
				newStack.append(spell)
		self.stack=newStack
'''
	def printCastText(self):
		caster=getActorByID(self.casterID)
		if self.usedHand%10==1:
			handName=caster.LHName
		elif self.usedHand%10==2:
			handName=caster.RHName
		else:
			handName=''
		target=getActorByID(self.targetID)
		
		print(caster.name+'uses'+handName+' to cast '+self.name+' at '+target.name)
'''

class WarlocksSpellBook(SpellBook):
	def __init__(self):

		title ="Ravenblack's Warlocks (ParaFC Maladroit)"
		spellDict = {'C': '.', 'D': '.', 'F': '.', 'P': '.', 'S': '.', 'W': '.', 'T': '.'}
		SpellBook.__init__(self, title, spellDict)

		gestures='CDFPSW>-'
		maxSpellLength = 8

		self.spellDefinitions = [
[1,"Dispel Magic",["cDPW"],'self','castSpellDispelMagic'],
[2,"Counter Spell",["WPP","WWS"],'self','castSpellCounterSpell'],
[3,"Magic Mirror",["cw"],'self','castSpellMagicMirror'],
[4,"Summon Goblin",["SFW"],'self','castSpellSummonGoblin'],
[5,"Summon Ogre",["PSFW"],'self','castSpellSummonOgre'],
[6,"Summon Troll",["FPSFW"],'self','castSpellSummonTroll'],
[7,"Summon Giant",["WFPSFW"],'self','castSpellSummonGiant'],
[8,"Summon Fire Elemental",["cWSSW"],'nobody','castSpellSummonFireElemental'],
[9,"Summon Ice Elemental",["cSWWS"],'nobody','castSpellSummonIceElemental'],
[10,"Haste",["PWPWWc"],'self','castSpellHaste'],
[11,"Time Stop",["SPPc","SPPFD"],'self','castSpellTimeStop'],
[12,"Protection",["WWP"],'self','castSpellProtection'],
[13,"Resist Heat",["WWFP"],'self','castSpellresistHeat'],
[14,"Resist Cold",["SSFP"],'self','castSpellResistCold'],
[15,"Paralysis",["FFF"],'opponent','castSpellParalysis'],
[16,"Amnesia",["DPP"],'opponent','castSpellAmnesia'],
[17,"Fear",["SWD"],'opponent','castSpellFear'],
[18,"Maladroitness",["DSF"],'opponent','castSpellMaladroitness'],
[19,"Charm Monster",["PSDD"],'self','castSpellCharmMonster'],
[20,"Charm Person",["PSDF"],'opponent','castSpellCharmPerson'],
[21,"Disease",["DSFFFc"],'opponent','castSpellDisease'],
[22,"Poison",["DWWFWD"],'opponent','castSpellPoison'],
[23,"Cure Light Wounds",["DFW"],'self','castSpellCureLightWounds'],
[24,"Cure Heavy Wounds",["DFPW"],'self','castSpellCureHeavyWounds'],
[25,"Anti-Spell",["SPFP"],'opponent','castSpellAntiSpell'],
[26,"Blindness",["DFWFd","DWFFd"],'opponent','castSpellBlindness'],
[27,"Invisibility",["PPws"],'self','castSpellInvisibility'],
[28,"Permanency",["SPFPSDW"],'self','castSpellPermanency'],
[29,"Delay Effect",["DWSSSP"],'self','castSpellDelayEffect'],
[30,"Remove Enchantment",["PDWP"],'opponent','castSpellRemoveEnchantment'],
[31,"Shield",["P"],'self','castSpellShield'],
[32,"Magic Missile",["SD"],'self','castSpellMagicMissile'],
[33,"Cause Light Wounds",["WFP"],'opponent','castSpellCauseLightWounds'],
[34,"Cause Heavy Wounds",["WPFD"],'opponent','castSpellCauseHeavyWounds'],
[35,"Fireball",["FSSDD"],'opponent','castSpellFireball'],
[36,"Lightning Bolt",["DFFDD"],'opponent','castSpellLightningBolt'],
[37,"Clap of Lightning",["WDDc"],'opponent','castSpellClapOfLightning'],
[38,"Finger of Death",["PWPFSSSD"],'opponent','castSpellFingerOfDeath'],
[39,"Fire Storm",["SWWc"],'nobody','castSpellFireStorm'],
[40,"Ice Storm",["WSSc"],'nobody','castSpellIceStorm']
]

		stateBasedEffects = [
[1,"Surrender",["p"],'self'],
[2,"Stab",["T"],'opponent']
]

		for spellDefinition in self.spellDefinitions:
			self.addSpell(spellDefinition)
		#TODO SBE

	def putDelayedSpellOnStack(self,participantID):
		p=getActorByID(participantID)
		if p.stateDelayedSpell:
			spellStack.add(p.stateDelayedSpell)

	def selectSpellsForStack(self,matchedSpells,playerOrders,spellStack):

		castSpellLH=castSpellRH=castSpellBH=0

		if playerOrders['orderSpellLH']>0:
			castSpellLH=searchSpellSetByID(matchedSpells['possibleSpellsLH'],playerOrders['orderSpellLH'])
			if castSpellLH:
				castSpellLH.usedHand=1

		if playerOrders['orderSpellRH']>0:
			castSpellRH=searchSpellSetByID(matchedSpells['possibleSpellsRH'],playerOrders['orderSpellRH'])
			if castSpellRH:
				castSpellRH.usedHand=2

		if (not castSpellLH) and (not castSpellRH): # check if we can cast a spell from both hands
			castSpellBH=searchSpellSetByLength(matchedSpells['possibleSpellsLH'],castSpellBH,2)
			if castSpellBH:
				castSpellBH.usedHand=1
			castSpellBH2=searchSpellSetByLength(matchedSpells['possibleSpellsRH'],castSpellBH,2)
			if castSpellBH2 and (castSpellBH!=castSpellBH2):
				castSpellBH=castSpellBH2
				castSpellBH.usedHand=2

		if (not castSpellBH) and (not castSpellLH): # we cannot cast anything from BH and nothing pre-selected for LH
			castSpellLH=searchSpellSetByLength(matchedSpells['possibleSpellsLH'],castSpellLH,1)
			if castSpellLH:
				castSpellLH.usedHand=1

		if (not castSpellBH) and (not castSpellRH):  # we cannot cast anything from BH and nothing pre-selected for RH
			castSpellRH=searchSpellSetByLength(matchedSpells['possibleSpellsRH'],castSpellRH,1)
			if castSpellRH:
				castSpellRH.usedHand=2

		if castSpellLH:
			castSpellLH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellLH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs, aliveOpponentsMatchIDs )
			castSpellLH.casterID = playerOrders['participantID']
			castSpellLH.castTurn = currentTurn
			spellStack.add(castSpellLH)
		if castSpellRH:
			castSpellRH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellRH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs, aliveOpponentsMatchIDs )
			castSpellRH.casterID = playerOrders['participantID']
			castSpellRH.castTurn = currentTurn
			spellStack.add(castSpellRH)
		if castSpellBH:
			if castSpellBH.usedHand==1:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellBH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs, aliveOpponentsMatchIDs )
			if castSpellBH.usedHand==2:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellBH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs, aliveOpponentsMatchIDs )
			castSpellBH.casterID = playerOrders['participantID']
			castSpellBH.castTurn = currentTurn
			spellStack.add(castSpellBH)

		return spellStack

	def checkSpellTarget(self,spell,checkParticipants=1,checkHands=1,checkMonsters=1,checkBlindness=1,checkInvisibility=1,checkMMirror=1):

		caster=matchParticipants.getParticipantByID(spell.casterID)
		if not caster:
			#TODO spell with no caster - this check should be moved upwards
			#TODO is check stays here, remove spell from stack
			return

		if checkParticipants:
			if 1<=spell.targetID<=8: #spell is meant for a player
				if spell.targetID in aliveParticipantsIDs:  #is there an alive participant with this ID?
					target=matchParticipants.getParticipantByID(spell.targetID)
				else: #there is no participant with this ID now
					spell.targetID=0 #this generally should not happen, but we can safely change target to nobody

		if checkHands:
			if 11<=spell.targetID<=82: #spell is meant for a monster summoned from a hand
				if spell.targetID in aliveParticipantsHandsIDs: #is there a hand with this ID?
					target=matchMonsters.getMonsterByTurnAndHand(currentTurn,spell.targetID)
					if target: #there is a hand with this ID and it did summon monster this turn
						spell.targetID=target.ID
					else: #there is a hand with this ID, but it didn't summon monster this turn
						#log(caster.name+' casts '+spell.name+' at monster '+handOwner.name+' summons with '+handName+'.')
						spell.targetID=0
				else: #there is no hand with this ID now
					spell.targetID=0 #this generally should not happen, but we can safely change target to nobody
		
		if checkMonsters:
			if spell.targetID>100: #spell is meant for a monster
				if spell.targetID in aliveMonstersIDs:  #is there an alive monster with this ID?
					target=matchMonsters.getMonsterByID(spell.targetID)
				else: #there is no monster with this ID now
					spell.targetID #this generally should not happen, but we can safely change target to nobody

		if (spell.targetID and not target): #if targetID was for some reason not in any range allocated for targets we check
			spell.targetID=0 #this generally should not happen, but we can safely change target to nobody

		if spell.targetID and caster.ID!=target.ID: #we cast this spell at another participant or a monster
			if checkBlindness and caster.statuses['Blindness']: #caster is Blind
				log(caster.name+' casts '+spell.name+' at '+target.name+' but misses due to blindness.')
				spell.targetID=0 #redirect to nobody
			if checkInvisibility and target.statuses['Invisibility']: #target is Invisible
				log(caster.name+' casts '+spell.name+' at '+target.name+' but misses due to invisibility.')
				spell.targetID=0 #redirect to nobody
			if checkMMirror and target.statuses['Mmirror']: #target protected by Magic Mirror
				if caster.statuses['Mmirror']: #caster is also protected by Magic Mirror
					log(caster.name+' casts '+spell.name+' at '+target.name+'. The spell bounces between Magic Mirrors until it is gone.')
					#TODO remove spell from stack
				else:
					log(caster.name+' casts '+spell.name+' at '+target.name+'. The spell bounces off Magic Mirror back to '+caster.name+'.')
					spell.targetID=caster.ID #spell is mirrored
					target=caster
					
		if spell.targetID==0: #we cast this spell at nobody
			log(caster.name+' casts '+spell.name+' at nobody.')
		else:
			log(caster.name+' casts '+spell.name+' at '+target.name+'.')

		#return
				
	"""
	def checkSpellTarget2(self,casterID,targetID,spellName): #this check should be mostly the same for all spells with ID>=10 (after summons)
	
		caster=matchParticipants.getParticipantByID(casterID)
	
		if targetID>100: #target type monster
			target=matchMonsters.getMonsterByID(targetID)
			if (not target): #target ID is not in the list of creatures or dead
				targetID=0
		elif targetID>10: #target type hand
			handOwner=matchParticipants.getParticipantByID(targetID//10)
			handName=matchParticipants.getHandNameByID(targetID)
			if target and handName:
				log(caster.name+' casts '+spellName+' at monster '+handOwner.name+' summons with '+handName+'.')
			#TODO check if the monster or elem was summoned with targeted hand; update targetID if it was
			else:
				targetID=0
		elif targetID>0: #target type player
			target=matchParticipants.getParticipantByID(targetID)
			if (casterID!=targetID):
				if (caster.statuses['Blindness']>0):
					log(caster.name+' casts '+spellName+' at '+target.name+' but misses due to blindness.')
					targetID=0
				elif (target.statuses['Invisibility']>0):
					log(caster.name+' casts '+spellName+' at '+target.name+' but misses due to invisibility.')
					targetID=0
		
		if targetID==0: #cast at nobody
			log(caster.name+' casts '+spellName+' at nobody.')
			#Haste at nobody has no visible effect in warlocks
			return

		if target.statuses['Mmirror']>0:
			if targetID!=casterID: #self mirror ignored for other self casts
				if caster.statusMmirror>0: #both caster and target are mirrored
					log(caster.name+' casts '+spellName+' at '+target.name+'. The spell bounces between Magic Mirrors until it is gone.')
					return
				else:
					log(caster.name+' casts '+spellName+' at '+target.name+'. The spell bounces off Magic Mirror back to '+caster.name+'.')
					targetID=casterID
					target=caster

		return targetID
	"""

	def castSpellDispelMagic(self,spell):
		
		self.checkSpellTarget(spell,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		#remove spells with ID!=1 from stack
		spellStack.filter([spell.ID])
		#remove all effects from all participants
		for p in matchParticipants:
			if p.isAlive:
				p.statuses={
		'Pshield': 0, 
		'Mshield': 0,
		'Mmirror': 0,
		'Haste': 0,
		'Timestop': 0,
		'ResistHeat': 0,
		'ResistCold': 0,
		
		'Paralysis': 0,
		'Amnesia': 0,
		'Fear': 0,
		'Maladroitness': 0,
		'CharmPerson': 0,
		'CharmMonster': 0,
		
		'Disease': 0,
		'Poison': 0,
		'Blindness': 0,
		'Invisibility': 0,
		'Permanency': 0,
		'DelayEffect': 0
		}

		#give target statusPshield=1
		if spell.targetID in aliveParticipantsIDs:
			target=matchParticipants.getParticipantByID(spell.targetID)
		elif spell.targetID in aliveMonstersIDs:	
			target=matchMonsters.getMonsterByID(spell.targetID)
		if target:
			target.statuses['Pshield']=1
		#mark all monsters for death EOT
		#TODO
		return
				
	def castSpellCounterSpell(self,spell):
		
		self.checkSpellTarget(spell,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if spell.targetID in aliveParticipantsIDs:
			target=matchParticipants.getParticipantByID(spell.targetID)
		elif spell.targetID in aliveMonstersIDs:	
			target=matchMonsters.getMonsterByID(spell.targetID)

		if target: #cast at target
			log(target.name+' is covered by a magical glowing shield.')
			target.statuses['Pshield']=1
			target.statuses['Mshield']=1
		else: #cast at nobody
			log('A Counter Spell drifts away aimlessly.')

	def castSpellMagicMirror(self,spell):

		self.checkSpellTarget(spell,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if spell.targetID in aliveParticipantsIDs:
			target=matchParticipants.getParticipantByID(spell.targetID)
		elif spell.targetID in aliveMonstersIDs:	
			target=matchMonsters.getMonsterByID(spell.targetID)

		if target: #cast at target
			log(target.name+' is covered by a reflective shield.')
			target.statuses['Pshield']=1
			target.statuses['Mshield']=1
		else: #cast at nobody
			log('A Magic Mirror dissipates into the air.')

	def castSpellSummonGoblin(self,spell):
		monsterType=1
#		spellName=spell.name
		self.castSpellSummonMonster(spell,monsterType)

	def castSpellSummonOgre(self,spell):
		monsterType=2
		self.castSpellSummonMonster(spell,monsterType)

	def castSpellSummonTroll(self,spell):
		monsterType=3
		self.castSpellSummonMonster(spell,monsterType)

	def castSpellSummonGiant(self,spell):
		monsterType=4
		self.castSpellSummonMonster(spell,monsterType)

	def castSpellSummonFireElemental(self,spell):
		monsterType=5
		self.castSpellSummonMonster(spell,monsterType)

	def castSpellSummonIceElemental(self,spell):
		monsterType=6
		self.castSpellSummonMonster(spell,monsterType)

	def castSpellSummonMonster(self,spell,monsterType):
		
		caster=matchParticipants.getParticipantByID(spell.casterID)
		newMonster=WarlocksMonster(spell.casterID,monsterType,spell.casterID,spell.casterID*10+spell.usedHand,spell.castTurn)

		if monsterType in [1,2,3,4]:
		
			self.checkSpellTarget(spell,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

			if spell.targetID in aliveParticipantsIDs:
				target=matchParticipants.getParticipantByID(spell.targetID)
				controllerID=target.ID
			elif spell.targetID in aliveMonstersIDs:	
				target=matchMonsters.getMonsterByID(spell.targetID)
				controllerID=target.controllerID

			if target.statuses['Mshield']>0:
				log(caster.name+"'s "+newMonster.spellName+' is absorbed into a Counterspell glow.')
				return
	
			#if targetID>100:
			#	newMonster.controllerID=target.controllerID
			#else:
			#	newMonster.controllerID=targetID
		elif monsterType in [5,6]:
		
			target=0#matchParticipants.getParticipantByID(spell.targetID)
			spell.targetID=0
			newMonster.controllerID=spell.casterID
		
		if target:
			targetName=target.name
		else:
			targetName='nobody'
		
		monsterID=100+matchMonsters.monsterCount+1
		newMonster.setIDs(monsterID)
		matchMonsters.monsterList.append(newMonster)
		aliveMonstersIDs.append(newMonster.ID)
		log(newMonster.name+' is summoned to serve '+caster.name+'.') #TODO elems get their own line 'appear in a roar of flame' or smth

	def castSpellHaste(self,spell):

		self.checkSpellTarget(spell,1,1,1,1,1,1)

		if spell.targetID in aliveParticipantsIDs:
			target=matchParticipants.getParticipantByID(spell.targetID)
		elif spell.targetID in aliveMonstersIDs:
			target=matchMonsters.getMonsterByID(spell.targetID)
	
		if target.statuses['Mshield']>0:
			log(caster.name+' casts '+spellName+' at '+target.name+'.')
			log(target.name+' shield sparkles rapidly for a moment.')
		else:
			target.statuses['Haste']=3
	
class WarlocksActor(Actor):
	def __init__(self,actorType,name,HP,maxHP):
		Actor.__init__(self,actorType,name,HP,maxHP)

		self.statuses = {
		'Pshield': 0, 
		'Mshield': 0,
		'Mmirror': 0,
		'Haste': 0,
		'Timestop': 0,
		'ResistHeat': 0,
		'ResistCold': 0,
		
		'Paralysis': 0,
		'Amnesia': 0,
		'Fear': 0,
		'Maladroitness': 0,
		'CharmPerson': 0,
		'CharmMonster': 0,
		
		'Disease': 0,
		'Poison': 0,
		'Blindness': 0,
		'Invisibility': 0,
		'Permanency': 0,
		'DelayEffect': 0
		}
	
		self.stateMindSpells=0


class WarlocksParticipant(WarlocksActor):
	def __init__(self,playerID,playerName,teamID):
		
		participantStartingHP=15  #TODO move starting HP and max HP to separate settings?
		participantMaxHP=16
		actorType=1 # participant		
		WarlocksActor.__init__(self,actorType,playerName,participantStartingHP,participantMaxHP)

		self.playerID=playerID
		self.teamID=teamID

		self.stateDelayedSpell=0
		
		self.stateStab=0
		self.stateCastClapOfLightning=0
		self.stateSurrender=0

	def setIDs(self,participantID):
		self.ID=participantID
		self.LHID=participantID*10+1
		self.RHID=participantID*10+2
		self.LHName='Left Hand'
		self.RHName='Right Hand'

	def printParticipantStatus(self):
		statusStr=self.actorStatusReport()
		print(statusStr)
		
class WarlocksMonster(WarlocksActor):
	def __init__(self,controllerID,monsterType,summonerID,summonerHandID,summonTurn):
		
		self.monsterTypes={
1: {'className': 'Goblin', 'startHP': 1, 'maxHP': 2}, 
2: {'className': 'Ogre', 'startHP': 2, 'maxHP': 3}, 
3: {'className': 'Troll', 'startHP': 3, 'maxHP': 4}, 
4: {'className': 'Giant', 'startHP': 4, 'maxHP': 5},
5: {'className': 'Fire Elemental', 'startHP': 3, 'maxHP': 4}, 
6: {'className': 'Ice Elemental', 'startHP': 3, 'maxHP': 4}
}
		if monsterType not in self.monsterTypes:
			return

		self.controllerID=controllerID
		self.monsterType=monsterType
		self.spellName='Summon '+self.monsterTypes[monsterType]['className']
		monsterName=self.generateMonsterName(monsterType)
		self.attackID=0
		self.summonerID=summonerID
		self.summonerHandID=summonerHandID
		self.summonTurn=summonTurn
		actorType=2 # monster

		WarlocksActor.__init__(self,actorType,monsterName,self.monsterTypes[monsterType]['startHP'],self.monsterTypes[monsterType]['maxHP'])
	
		match monsterType:
			case 1 | 2 | 3 | 4: # Goblin | Ogre | Troll | Giant
				self.attacksAll=0
			case 5: # Fire Elemental
				self.attacksAll=1
				self.statuses['ResistHeat']=9999
			case 6: # Ice Elemental
				self.attacksAll=1
				self.statuses['ResistCold']=9999

	def generateMonsterName(self,monsterType):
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

	def setIDs(self,monsterID):
		self.ID=monsterID

	def printMonsterStatus(self):
		controller=matchParticipants.getParticipantByID(self.controllerID)
		controllerName=controller.name
		attackTarget=matchParticipants.getParticipantByID(self.attackID)
		if attackTarget:
			attackTargetName=attackTarget.name
		else:
			attackTargetName='nobody'
		statusStr=self.actorStatusReport()+', Controlled by: '+controllerName+', attacking: '+attackTargetName
		print(statusStr)

class WarlocksParticipants:
	
	def __init__(self):
		self.participantCount=0
		self.participantList=[]

	def addParticipant(self,playerID,playerName,teamID):
		newParticipant=WarlocksParticipant(playerID,playerName,teamID)
		if not newParticipant:
			return #TODO error participant not created
		self.participantCount+=1
		newParticipant.setIDs(self.participantCount)
		self.participantList.append(newParticipant)

	def getParticipantByID(self,ID,searchAliveOnly=1):
		for p in self.participantList:
			if p.ID==ID:
				if searchAliveOnly:
					if p.isAlive==1:
						return p
					else:
						break	
				else:	
					return p

	def getHandName(self,ID):
		for p in self.participantList:
			if p.LHID==ID:
				return p.LHName
			elif p.RHID==ID:
				return p.RHName

	def getAliveParticipantsIDs(self):
		l=[]
		for p in self.participantList:
			if p.isAlive:
				l.append(p.ID)
		return l

	def getAliveOpponentsIDs(self,participantID):
		p=self.getParticipantByID(participantID)
		teamID=p.teamID
		l=[]
		for p in self.participantList:
			if p.isAlive and p.teamID!=teamID:
				l.append(p.ID)
		return l

	def getAliveParticipantsHandsIDs(self):
		l=[]
		for p in self.participantList:
			if p.isAlive:
				l.append(p.LHID)
				l.append(p.RHID)
		return l

class WarlocksMonsters:

	def __init__(self):
		self.monsterCount=0
		self.monsterList=[]

	def addMonster(self,controllerID,monsterType,summonerID,summonerHandID,summonTurn):
		newMonster=WarlocksMonster(controllerID,monsterType,summonerID,summonerHandID,summonTurn)
		if not newMonster:
			return #TODO error monster not created
		self.monsterCount+=1
		newMonster.setIDs(self.monsterCount+100)
		self.monsterList.append(newMonster)

	def getMonsterByID(self,ID,searchAliveOnly=1):
		for m in self.monsterList:
			if m.ID==ID:
				if searchAliveOnly:
					if m.isAlive==1:
						return m
					else:
						break
				else:	
					return m

	def getMonsterByTurnAndHand(self,turn,handID,searchAliveOnly=1):
		for m in self.monsterList:
			if m.summonerHandID==handID and m.summonTurn==turn:
				if searchAliveOnly:
					if m.isAlive==1:
						return m
					else:
						break
				else:	
					return m

	def getAliveMonstersIDs(self):
		l=[]
		for m in self.monsterList:
			if m.isAlive:
				l.append(m.ID)
		return l


def getActorByID(actorID):
	target=0
	if 1<actorID<8:
		target=matchParticipants.getParticipantByID(actorID)
	elif actorID>100:
		target=matchMonsters.getMonsterByID(actorID)
	return target

#TODO this should be actually logged with casterID to preserve visibility and message type for colour - need to list types and colours first
def log(str):
	print(str)

def tmpInitMatchActors():

	matchPlayersInit=[
{'playerID': 123, 'playerName': 'BioLogIn', 'teamID': 1},
{'playerID': 445, 'playerName': 'TestFoe', 'teamID': 2}
]
	for p in matchPlayersInit:
		matchParticipants.addParticipant(p['playerID'], p['playerName'], p['teamID'])

	matchCreaturesInit=[
{'controllerID': 1, 'monsterType': 2, 'summonerID': 1, 'summonerHandID': 1, 'summonTurn': 4},
{'controllerID': 2, 'monsterType': 1, 'summonerID': 2, 'summonerHandID': 2, 'summonTurn': 3}
]
	for c in matchCreaturesInit:
		matchMonsters.addMonster(c['controllerID'], c['monsterType'], c['summonerID'], c['summonerHandID'], c['summonTurn'])

def tmpPrintMatchActorsStatus():
	for p in matchParticipants.participantList:
		p.printParticipantStatus()
	for c in matchMonsters.monsterList:
		c.printMonsterStatus()

def tmpMakeTurn():

	ordersTurn = {
1: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 1,
	'gesturesLH': 'PCWWPD', #consider gesture orders parsed and attached for now
	'gesturesRH': 'DCPSFW',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': 1,
	'orderTargetRH': 1,
	'castDelayedSpell': 0
},
2: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 2,
	'gesturesLH': 'PWPWWD', #consider gesture orders parsed and attached for now
	'gesturesRH': 'DDPSFD',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': 101,
	'orderTargetRH': -1,
	'castDelayedSpell': 0
}
}

	currentSpellBook=WarlocksSpellBook()

	spellStack=WarlocksSpellStack()

	for participantID in ordersTurn:
		matchedSpells=currentSpellBook.matchSpellPattern(ordersTurn[participantID]['gesturesLH'],ordersTurn[participantID]['gesturesRH'])
		aliveOpponentsMatchIDs=matchParticipants.getAliveOpponentsIDs(participantID)
		currentSpellBook.selectSpellsForStack(matchedSpells,ordersTurn[participantID],spellStack)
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

def dprint(*args):
#	from inspect import currentframe, getframeinfo
#	print('LINE',getframeinfo(currentframe()).lineno,*args)
	print('!',*args)

matchParticipants=WarlocksParticipants()
matchMonsters=WarlocksMonsters()

aliveParticipantsIDs=aliveParticipantsHandsIDs=aliveMonstersIDs=aliveTargetsIDs=aliveOpponentsMatchIDs=[]
currentTurn=6

tmpInitMatchActors()

print('Turn ',currentTurn,' starts.')
tmpPrintMatchActorsStatus()

aliveParticipantsIDs=matchParticipants.getAliveParticipantsIDs()
aliveParticipantsHandsIDs=matchParticipants.getAliveParticipantsHandsIDs()
aliveMonstersIDs=matchMonsters.getAliveMonstersIDs()
aliveTargetsIDs=aliveParticipantsIDs+aliveParticipantsHandsIDs+aliveMonstersIDs

tmpMakeTurn()

print('Turn ',currentTurn,' ends.')
tmpPrintMatchActorsStatus()
