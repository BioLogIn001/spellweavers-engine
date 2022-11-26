from class_spell import SpellStack, SpellBook, searchSpellSetByID, searchSpellSetByLength
from class_actor import Actor
import random

class WarlocksSpellStack(SpellStack):
	def __init__(self):
		SpellStack.__init__(self)

	def cast(self,currentSpellBook):

		for spell in self.stack:
			for d in currentSpellBook.spellDefinitions:
				if spell.ID==d[0]:
					funcName=getattr(currentSpellBook,'cast'+d[4])
					funcName(spell)
					break

	def resolve(self,currentSpellBook):

		for spell in self.stack:
			if spell.resolve==1:
				for d in currentSpellBook.spellDefinitions:
					if spell.ID==d[0]:
						funcName=getattr(currentSpellBook,'resolve'+d[4])
						funcName(spell)
						break

	def checksBeforeResolution(self,currentSpellBook):

		for p in matchParticipants.participantList: #checking multiple mindspells on participants
			if p.isAlive and p.stateMindSpellsThisTurn>1:
				p.removeMindSpells()
				for s in self.stack:
					if s.targetID==p.ID and s.resolve==1 and s.ID in [15,16,17,178,19,20]:
						s.resolve=0
				log(p.name+" shakes his head and regains control, as enchantments cancel each other out.")
		for m in matchMonsters.monsterList: #checking multiple mindspells on monsters
			if m.isAlive and m.stateMindSpellsThisTurn>1:
				m.removeMindSpells()
				for s in self.stack:
					if s.targetID==m.ID and s.resolve==1 and s.ID in [15,16,17,178,19,20]:
						s.resolve=0
				log(m.name+" shakes his head and regains control, as enchantments cancel each other out.")

		#TODO here we check for elem+storm interactions
		fireStormsThisTurn=0
		iceStormsThisTurn=0
		for p in matchParticipants.participantList:
			if p.isAlive:
				fireStormsThisTurn+=p.stateFireStormsThisTurn
				iceStormsThisTurn+=p.stateIceStormsThisTurn
		fireElementalIDs=matchMonsters.getMonsterByType(5)
		fireElementalExists=len(fireElementalIDs)
		iceElementalIDs=matchMonsters.getMonsterByType(6)
		iceElementalExists=len(iceElementalIDs)
		if fireStormsThisTurn:
			if iceStormsThisTurn:
				for s in self.stack:
					if s.resolve==1 and s.ID in [39,40]:
						s.resolve=0
				log("Fire and Ice storms cancel each other out, leaving just a gentle breeze.")
			if iceElementalExists:
				for s in self.stack:
					if s.resolve==1 and s.ID in [39]:
						s.resolve=0
				for e in iceElementalIDs:
					matchMonsters.monsterList[e].setDestroyBeforeAttack()
				log("Ice Elemental melts, calming and cooling the Fire Storm.")
			if fireElementalExists:
				for e in fireElementalIDs:
					matchMonsters.monsterList[e].setDestroyBeforeAttack()
				log("The Fire Elemental flies away with the storm.")

		if iceStormsThisTurn:
			#if fireStormsThisTurn:
			#	for s in self.stack:
			#		if s.resolve==1 and s.ID in [39,40]:
			#			s.resolve=0
			#	log("Fire and Ice storms cancel each other out, leaving just a gentle breeze.")
			if fireElementalExists:
				for s in self.stack:
					if s.resolve==1 and s.ID in [40]:
						s.resolve=0
				for e in fireElementalIDs:
					matchMonsters.monsterList[e].setDestroyBeforeAttack()
				log("The Fire Elemental melts the oncoming Ice Storm, and is destroyed by the ensuing water.")
			if iceElementalExists:
				for e in iceElementalIDs:
					matchMonsters.monsterList[e].setDestroyBeforeAttack()
				log("The Ice Elemental flies away with the storm.")

	#TODO consider how perm mindspell works and how a new cast overwrites cast length
	# also perm para + once para should clear for 1 turn, same for other mindspells
	# maybe that warrants a separate set of statuses?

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
[1,"Dispel Magic",["cDPW"],'self','SpellDispelMagic'],
[2,"Counter Spell",["WPP","WWS"],'self','SpellCounterSpell'],
[3,"Magic Mirror",["cw"],'self','SpellMagicMirror'],
[4,"Summon Goblin",["SFW"],'self','SpellSummonGoblin'],
[5,"Summon Ogre",["PSFW"],'self','SpellSummonOgre'],
[6,"Summon Troll",["FPSFW"],'self','SpellSummonTroll'],
[7,"Summon Giant",["WFPSFW"],'self','SpellSummonGiant'],
[8,"Summon Fire Elemental",["cWSSW"],'nobody','SpellSummonFireElemental'],
[9,"Summon Ice Elemental",["cSWWS"],'nobody','SpellSummonIceElemental'],
[10,"Haste",["PWPWWc"],'self','SpellHaste'],
[11,"Time Stop",["SPPc","SPPFD"],'self','SpellTimeStop'],
[12,"Protection",["WWP"],'self','SpellProtection'],
[13,"Resist Heat",["WWFP"],'self','SpellResistHeat'],
[14,"Resist Cold",["SSFP"],'self','SpellResistCold'],
[15,"Paralysis",["FFF"],'opponent','SpellParalysis'],
[16,"Amnesia",["DPP"],'opponent','SpellAmnesia'],
[17,"Fear",["SWD"],'opponent','SpellFear'],
[18,"Maladroitness",["DSF"],'opponent','SpellMaladroitness'],
[19,"Charm Monster",["PSDD"],'self','SpellCharmMonster'],
[20,"Charm Person",["PSDF"],'opponent','SpellCharmPerson'],
[21,"Disease",["DSFFFc"],'opponent','SpellDisease'],
[22,"Poison",["DWWFWD"],'opponent','SpellPoison'],
[23,"Cure Light Wounds",["DFW"],'self','SpellCureLightWounds'],
[24,"Cure Heavy Wounds",["DFPW"],'self','SpellCureHeavyWounds'],
[25,"Anti-Spell",["SPFP"],'opponent','SpellAntiSpell'],
[26,"Blindness",["DFWFd","DWFFd"],'opponent','SpellBlindness'],
[27,"Invisibility",["PPws"],'self','SpellInvisibility'],
[28,"Permanency",["SPFPSDW"],'self','SpellPermanency'],
[29,"Delay Effect",["DWSSSP"],'self','SpellDelayEffect'],
[30,"Remove Enchantment",["PDWP"],'opponent','SpellRemoveEnchantment'],
[31,"Shield",["P"],'self','SpellShield'],
[32,"Magic Missile",["SD"],'self','SpellMagicMissile'],
[33,"Cause Light Wounds",["WFP"],'opponent','SpellCauseLightWounds'],
[34,"Cause Heavy Wounds",["WPFD"],'opponent','SpellCauseHeavyWounds'],
[35,"Fireball",["FSSDD"],'opponent','SpellFireball'],
[36,"Lightning Bolt",["DFFDD"],'opponent','SpellLightningBolt'],
[37,"Clap of Lightning",["WDDc"],'opponent','SpellClapOfLightning'],
[38,"Finger of Death",["PWPFSSSD"],'opponent','SpellFingerOfDeath'],
[39,"Fire Storm",["SWWc"],'nobody','SpellFireStorm'],
[40,"Ice Storm",["WSSc"],'nobody','SpellIceStorm']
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

		castSpellLH=None
		castSpellRH=None
		castSpellBH=None
		#there is an issue where sometimes if both players have the same spell changing for example castSpellLH on the second pass changes spellstack entry for the first player
		#TODO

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
			#for s in spellStack.stack:
			#	dprint('!!',playerOrders['participantID'],s.casterID,s.targetID)
			castSpellLH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellLH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs)
			castSpellLH.casterID = playerOrders['participantID']
			castSpellLH.castTurn = currentTurn
			spellStack.add(castSpellLH)
			#for s in spellStack.stack:
			#	dprint('!!',playerOrders['participantID'],s.casterID,s.targetID)
		if castSpellRH:
			castSpellRH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellRH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs)
			castSpellRH.casterID = playerOrders['participantID']
			castSpellRH.castTurn = currentTurn
			spellStack.add(castSpellRH)
		if castSpellBH:
			if castSpellBH.usedHand==1:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellBH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs)
			if castSpellBH.usedHand==2:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellBH.defaultTarget, playerOrders['participantID'], aliveTargetsIDs)
			castSpellBH.casterID = playerOrders['participantID']
			castSpellBH.castTurn = currentTurn
			spellStack.add(castSpellBH)

	def checkSpellTarget(self,spell,checkParticipants=1,checkHands=1,checkMonsters=1,checkBlindness=1,checkInvisibility=1,checkMMirror=1):

		caster=matchParticipants.getParticipantByID(spell.casterID)
		target=None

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

		#TODO check logic against cornercases - is both caster is blind AND target is invis, what is printed? what if MMirror is also present?
		if spell.targetID and caster.ID!=target.ID: #we cast this spell at another participant or a monster
			if checkBlindness and caster.statuses['Blindness']: #caster is Blind
				log(caster.name+' casts '+spell.name+' at '+target.name+' but misses due to blindness.')
				spell.targetID=0 #redirect to nobody
			if checkInvisibility and target.statuses['Invisibility']: #target is Invisible
				log(caster.name+' casts '+spell.name+' at '+target.name+' but misses due to invisibility.')
				spell.targetID=0 #redirect to nobody
			if checkMMirror and target.statuses['MagicMirror']: #target protected by Magic Mirror
				if target.statuses['Blindness']:
					log(target.name+' reflects the spell at '+caster.name+', but misses due to Blindness.')
					spell.targetID=0
				elif caster.statuses['Invisibility']:
					log(target.name+' reflects the spell at '+caster.name+', but misses due to invisibility.')
					spell.targetID=0
				elif caster.statuses['MagicMirror']: #caster is also protected by Magic Mirror
					log(caster.name+' casts '+spell.name+' at '+target.name+'. The spell bounces between Magic Mirrors until it is gone.')
					spell.targetID=0
				else:
					log(caster.name+' casts '+spell.name+' at '+target.name+'. The spell bounces off Magic Mirror back to '+caster.name+'.')
					spell.targetID=caster.ID #spell is mirrored
					target=caster
					
		if spell.targetID==0: #we cast this spell at nobody
			log(caster.name+' casts '+spell.name+' at nobody.')
		else:
			log(caster.name+' casts '+spell.name+' at '+target.name+'.')
		
		return target

	def checksAfterResolution(self):

		#if both types of elems present, mark them for death before attacks
		fireElementalIDs=matchMonsters.getMonsterByType(5)
		fireElementalExists=len(fireElementalIDs)
		iceElementalIDs=matchMonsters.getMonsterByType(6)
		iceElementalExists=len(iceElementalIDs)

		if fireElementalExists and iceElementalExists:
			for e in fireElementalIDs:
				matchMonsters.setDestroyBeforeAttackByID(e)
			for e in iceElementalIDs:
				matchMonsters.setDestroyBeforeAttackByID(e)
			log("Opposing Elementals destroy each other!")

	def checksAfterCombat(self):

		for m in matchMonsters.monsterList:
			if m.isAlive:
				if m.HP<=0:
					matchMonsters.setDestroyEOTByID(m.ID)
					log(m.name+" dies.")
				else:
					for s in m.statuses:
						if m.statuses[s]!=9999:
							m.statuses[s]-=1

		for p in matchParticipants.participantList:
			if p.isAlive and p.HP<=0:
				matchParticipants.setDestroyEOTByID(p.ID)
				log(p.name+" dies.")

	def castSpellDispelMagic(self,spell):
		
		target = self.checkSpellTarget(spell,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced
		spell.resolve = 1

	def resolveSpellDispelMagic(self,spell):

		target=getActorByID(spell.targetID)

		#spellStack.filter([spell.ID]) #remove spells with ID!=1 from stack
		for s in spellStack.stack:
			if s.ID!=1:
				s.resolve=0
		
		for p in matchParticipants: #remove all effects from all participants
			if p.isAlive:
				p.initStatuses()

		if target: #give Shield to the target
			target.statuses['PShield']=1

		for m in matchMonsters.monsterList: #destroy all monsters EOT
			if m.isAlive:
				m.setDestroyEOT()

		log('All magical effects are erased! All other spells fail!')
				
	def castSpellCounterSpell(self,spell):
		
		target=self.checkSpellTarget(spell,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if not target: #cast at nobody
			log('A Counter Spell drifts away aimlessly.')
		else: #cast at target
			spell.resolve = 1

	def resolveSpellCounterSpell(self,spell):

		target=getActorByID(spell.targetID)
		log(target.name+' is covered by a magical glowing shield.')
		target.statuses['PShield']=1
		target.statuses['MShield']=1

	def castSpellMagicMirror(self,spell):

		target=self.checkSpellTarget(spell,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if not target:
			log('A Magic Mirror dissipates into the air.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s Magic Mirror is absorbed into a glow.")
		else: #cast at target
			spell.resolve = 1

	def resolveSpellMagicMirror(self,spell):

		target=getActorByID(spell.targetID)
		log(target.name+' is covered by a reflective shield.')
		target.statuses['MagicMirror']=1

	def castSpellSummonGoblin(self,spell):

		#monsterType=1
		target=self.checkSpellTarget(spell,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Goblin is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonGoblin(self,spell):

		monsterType=1
		self.resolveSpellSummonMonster(spell,monsterType)

	def castSpellSummonOgre(self,spell):

		#monsterType=2
		target=self.checkSpellTarget(spell,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Ogre is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonOgre(self,spell):

		monsterType=2
		self.resolveSpellSummonMonster(spell,monsterType)

	def castSpellSummonTroll(self,spell):
		
		#monsterType=3
		target=self.checkSpellTarget(spell,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Troll is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonTroll(self,spell):

		monsterType=3
		self.resolveSpellSummonMonster(spell,monsterType)

	def castSpellSummonGiant(self,spell):
		
		#monsterType=4
		target=self.checkSpellTarget(spell,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Giant is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonGiant(self,spell):

		monsterType=4
		self.resolveSpellSummonMonster(spell,monsterType)

	def castSpellSummonFireElemental(self,spell):
		
		spell.resolve=1

	def resolveSpellSummonFireElemental(self,spell):

		monsterType=5
		self.resolveSpellSummonMonster(spell,monsterType)

	def castSpellSummonIceElemental(self,spell):

		spell.resolve=1
		
	def resolveSpellSummonIceElemental(self,spell):

		monsterType=6
		self.resolveSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonMonster(self,spell,monsterType):
		
		caster=matchParticipants.getParticipantByID(spell.casterID)
		newMonster=WarlocksMonster(spell.casterID,monsterType,spell.casterID,spell.casterID*10+spell.usedHand,spell.castTurn)

		if monsterType in [1,2,3,4]:
		
			target=getActorByID(spell.targetID)

			if target.type==1: #player
				newMonster.controllerID=target.ID
			elif target.type==2: #monster
				newMonster.controllerID=target.controllerID
			monsterID=matchMonsters.getNextMonsterID()
			newMonster.setIDs(monsterID)

			orderedtargetID=-1
			if orderedtargetID==-1:
				orderedtargetID=random.choice(matchParticipants.getAliveOpponentsIDs(spell.casterID))
			newMonster.attackID=orderedtargetID

			matchMonsters.monsterList.append(newMonster)
			aliveMonstersIDs.append(newMonster.ID)
			log(newMonster.name+' is summoned to serve '+caster.name+'.')
	
		elif monsterType in [5,6]:
		
			target=None
			spell.targetID=0
			newMonster.controllerID=spell.casterID

			fireElementalIDs=matchMonsters.getMonsterByType(5)
			fireElementalExists=len(fireElementalIDs)
			iceElementalIDs=matchMonsters.getMonsterByType(6)
			iceElementalExists=len(iceElementalIDs)

			#remove previous elem of the same type right now
			if monsterType==5:
				if fireElementalExists: #there are previous fire elems
					for e in fireElementalIDs:
						matchMonsters.setDestroyNow(e)
			if monsterType==6:
				if iceElementalExists: #there are previous fire elems
					for e in iceElementalIDs:
						matchMonsters.setDestroyNow(e)
			#TODO messages for supplanting elems?

			monsterID=matchMonsters.getNextMonsterID()
			newMonster.setIDs(monsterID)
			matchMonsters.monsterList.append(newMonster)
			aliveMonstersIDs.append(newMonster.ID)
			if monsterType==5:
				log('A Fire Elemental appears in a furious roar of flame!')
			elif monsterType==6:
				log('An Ice Elemental appears in a sudden rush of arctic wind!')
			
	def castSpellHaste(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+' shield sparkles rapidly for a moment.')
		else:
			spell.resolve = 1

	def resolveSpellHaste(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['Haste']=3
		log(target.name+' speeds up!')

	def castSpellTimeStop(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+' shield looks thicker for a moment, then fades back.')
		else:
			spell.resolve = 1

	def resolveSpellTimeStop(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['TimeStop']=1
		log(target.name+' flickers out of time!')

	def castSpellProtection(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield looks momentarily more solid.")
		else:
			spell.resolve = 1

	def resolveSpellProtection(self,spell):
		
		target=getActorByID(spell.targetID)
		target.statuses['PShield']=3
		log(target.name+' is surrounded by a thick shimmering shield.')

	def castSpellResistHeat(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield looks thicker for a moment, then fades back.")
		else:
			spell.resolve = 1

	def resolveSpellResistHeat(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==5:
			#TODO A Resist Heat cast directly on a fire elemental will destroy it before it can attack that turn, but there is no effect on ice elementals.
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log('Fire Elemental is destroyed by a Resist Heat spell.')
			pass
		else:
			target.statuses['ResistHeat']=9999
			log(target.name+' is covered in a coat of sparkling frost.')

	def castSpellResistCold(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield looks thicker for a moment, then fades back.")
		else:
			spell.resolve = 1

	def resolveSpellResistCold(self,spell):
		
		target=getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==6:
			#TODO A Resist Cold cast directly on a ice elemental will destroy it before it can attack that turn, but there is no effect on fire elementals.
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log('Ice Elemental is destroyed by a Resist Cold spell.')
			pass
		else:
			target.statuses['ResistCold']=9999
			log(target.name+' is covered by a warm glow.')

	def castSpellParalysis(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellParalysis(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['Paralysis']=1
		target.paralyzedByID=caster.ID
		log(target.name+"'s hands start to stiffen.")

	def castSpellAmnesia(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellAmnesia(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['Amnesia']=1
		log(target.name+" starts to look blank.")

	def castSpellFear(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellFear(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['Fear']=1
		log(target.name+" cringes in fear.")

	def castSpellMaladroitness(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellMaladroitness(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['Maladroitness']=1
		log(target.name+" starts to lose coordination.")

	def castSpellCharmMonster(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellCharmMonster(self,spell):

		target=getActorByID(spell.targetID)

		if target.actorType==1: #participant
			log(target.name+" ignores "+caster.name+"'s appeal to his baser instincts.")
		else:
			target.controllerID=caster.ID
			log(target.name+" looks, glassy-eyed, at "+caster.name+".")

	def castSpellCharmPerson(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellCharmPerson(self,spell):

		target=getActorByID(spell.targetID)

		if target.actorType==2: #monster
			log(target.name+" appears unaffected by "+caster.name+"'s intellectual charms.")
		else:
			target.stateMindSpellsThisTurn+=1
			target.statuses['CharmPerson']=1
			target.charmedByID=caster.ID
			target.controllerID=caster.ID
			log(target.name+" looks intrigued by "+caster.name+".")

	def castSpellDisease(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellDisease(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+' starts coughing up blood.')
		else:
			target.statuses['Disease']=6
			log(target.name+" starts to look sick.")

	def castSpellPoison(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellPoison(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+' starts coughing up blood.')
		else:
			target.statuses['Poison']=6
			log(target.name+" starts to look sick.")

	def castSpellCureLightWounds(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1

	def resolveSpellCureLightWounds(self,spell):

		target=getActorByID(spell.targetID)
		target.increaseHP(1)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		log(target.name+" is healed.")

	def castSpellCureHeavyWounds(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1

	def resolveSpellCureHeavyWounds(self,spell):

		target=getActorByID(spell.targetID)
		target.increaseHP(2)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		target.statuses['Disease']=0
		log(target.name+" is healed.")

	def castSpellAntiSpell(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield fizzles slightly.")
		else:
			spell.resolve = 1

	def resolveSpellAntiSpell(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==1: #participant
			#TODO replace last gestures in LH and RH with '-
			log(target.name+"'s half-done spells fizzle and die.")

	def castSpellBlindness(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield disappears for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellBlindness(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['Blindness']=3
			log("Scales start to grow over "+target.name+"'s eyes!")
		elif target.type==2: #monster
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log(target.name+" is hit by a Blindness spell, and is annihilated by the magical overload.")

	def castSpellInvisibility(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield disappears for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellInvisibility(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['Invisibility']=3
			log(target.name+" begins to shimmer.")
		elif target.type==2: #monster
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log(target.name+" is hit by an Invisibility spell, and is annihilated by the magical overload.")

	def castSpellPermanency(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield intensified momentarily.")
		else:
			spell.resolve = 1

	def resolveSpellPermanency(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['Permanency']=3
			log(target.name+" begins glowing faintly.")

	def castSpellDelayEffect(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield intensified momentarily.")
		else:
			spell.resolve = 1

	def resolveSpellDelayEffect(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['DelayEffect']=3
			log(target.name+" begins glowing faintly.")

	def castSpellRemoveEnchantment(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield flickers, but remains firm.")
		else:
			spell.resolve = 1

	def resolveSpellRemoveEnchantment(self,spell):

		target=getActorByID(spell.targetID)
		target.removeEnchantments()
		if target.type==1: #participant
			target.statuses['DelayEffect']=3
			log(target.name+" begins glowing faintly.")
		elif target.type==2: #monster
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+" is hit by Remove Enchantment, and starts coming apart at the seams.")

	def castSpellShield(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('The shimmer of a shield briefly covers the circle, then dissolves.')
		elif target.statuses['MShield']>0:
			#log('No text')
			pass
		else:
			spell.resolve = 1

	def resolveSpellShield(self,spell):

		target=getActorByID(spell.targetID)
		target.statuses['PShield']=1
		log(target.name+" is covered by a shimmering shield.")

	def castSpellMagicMissile(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('A magic missile flies off into the distance.')
		elif target.statuses['PShield']>0:
			log("A magic missile bounces off "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellMagicMissile(self,spell):

		target=getActorByID(spell.targetID)
		target.decreaseHP(1)
		log(target.name+" is hit by a Magic Missile, for 1 damage.")

	def castSpellCauseLightWounds(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1

	def resolveSpellCauseLightWounds(self,spell):

		target=getActorByID(spell.targetID)
		target.decreaseHP(2)
		log("Wounds appear all over "+target.name+"'s body!")

	def castSpellCauseHeavyWounds(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1

	def resolveSpellCauseHeavyWounds(self,spell):

		target=getActorByID(spell.targetID)
		target.decreaseHP(3)
		log("Wounds appear all over "+target.name+"'s body!")

	def castSpellFireball(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('A fireball flies into the distance and burns itself out.')
		elif target.statuses['MShield']>0:
			log("A fireball strikes, and flames roar all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellFireball(self,spell):

#TODO
#An Ice Elemental is instantly destroyed (and does not attack on the turn) by Fire Storm, Summon Fire Elemental, Resist Cold, Fireball or Ice Storm. Each of these spells will be neutralised if an Ice Elemental is present, except Resist Cold or Ice Storm.
#The Fire Elemental melts the oncoming Ice Storm, and is destroyed by the ensuing water.
		target=getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==6:
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log('Ice Elemental is destroyed by a Fireball spell.')
		elif target.statuses['ResistHeat']==0:
			target.decreaseHP(5)
			log("A fireball strikes "+target.name+", burning him for 5 damage.")
		else:
			log("A fireball strikes, and flames roar around "+target.name+". He stands calmly in the inferno.")

	def castSpellLightningBolt(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellLightningBolt(self,spell):

		target=getActorByID(spell.targetID)
		target.decreaseHP(5)
		log(target.name+" is hit by a bolt of lightning, for 5 damage.")

	def castSpellClapOfLightning(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellClapOfLightning(self,spell):

		caster=getActorByID(spell.casterID)
		if caster.stateCastClapOfLightning==0:
			target=getActorByID(spell.targetID)
			target.decreaseHP(5)
			log(target.name+" is hit by a bolt of lightning, for 5 damage.")
			caster.stateCastClapOfLightning+=1
		else:
			log(target.name+" tries to cast Clap of Lightning, but doesn't have the charge for it.")

	def castSpellFingerOfDeath(self,spell):

		target=self.checkSpellTarget(spell,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		else:
			spell.resolve = 1

	def resolveSpellFingerOfDeath(self,spell):

		target=getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
		elif target.type==1:
			participantList.setDestroyEOT(spell.targetID)
		log(target.name+" is touched with the Finger of Death.")

	def castSpellFireStorm(self,spell):

		spell.resolve = 1
		caster=matchParticipants.getParticipantByID(spell.casterID)
		caster.stateFireStormsThisTurn+=1

	def resolveSpellFireStorm(self,spell):

		log("A Fire Storm rages through the circle!")
		for p in matchParticipants.participantList:
			if p.isAlive:
				if p.statuses['ResistHeat']>0:
					log(p.name+" basks in the heat of the Fire Storm.")
				else:	
					p.decreaseHP(5)
					log(p.name+" is burnt in the raging Fire Storm, for 5 damage.")
		for m in matchMonsters.monsterList:
			if m.isAlive:
				if m.statuses['ResistHeat']>0:
					log(m.name+" basks in the heat of the Fire Storm.")
				else:	
					m.decreaseHP(5)
					log(m.name+" is burnt in the raging Fire Storm, for 5 damage.")

	def castSpellIceStorm(self,spell):

		spell.resolve = 1
		caster=matchParticipants.getParticipantByID(spell.casterID)
		caster.stateIceStormsThisTurn+=1

	def resolveSpellIceStorm(self,spell):

		log("An Ice Storm rages through the circle!")
		for p in matchParticipants.participantList:
			if p.isAlive:
				if p.statuses['ResistCold']>0:
					log(p.name+" looks comfortable in the cooling Ice Storm.")
				else:	
					p.decreaseHP(5)
					log(p.name+" is frozen by the raging Ice Storm, for 5 damage.")
		for m in matchMonsters.monsterList:
			if m.isAlive:
				if m.statuses['ResistCold']>0:
					log(m.name+" looks comfortable in the cooling Ice Storm.")
				else:	
					m.decreaseHP(5)
					log(m.name+" is frozen by the raging Ice Storm, for 5 damage.")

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
		
		'Disease': 0,
		'Poison': 0,
		'Blindness': 0,
		'Invisibility': 0,
		'Permanency': 0,
		'DelayEffect': 0
		}
		self.stateMindSpellsThisTurn=0
		self.stateFireStormsThisTurn=0
		self.stateIceStormsThisTurn=0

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

		self.stateMindSpellsThisTurn=0
		self.paralyzedByID=0
		self.charmedByID=0

	def removeMindSpells(self):

		self.statuses['Paralysis'] = 0
		self.statuses['Amnesia'] = 0
		self.statuses['Fear'] = 0
		self.statuses['Maladroitness'] = 0
		self.statuses['CharmPerson'] = 0
		self.statuses['CharmMonster'] = 0

		self.stateMindSpellsThisTurn = 0
		self.paralyzedByID=0
		self.charmedByID=0

	def decreaseHP(self,diff):
		self.HP-=diff

	def increaseHP(self,diff):
		self.HP+=diff

class WarlocksParticipant(WarlocksActor):
	def __init__(self,playerID,playerName,teamID):
		
		participantStartingHP=15  #TODO move starting HP and max HP to separate settings?
		participantMaxHP=16
		actorType=1 # participant		
		WarlocksActor.__init__(self,actorType,playerName,participantStartingHP,participantMaxHP)

		self.playerID=playerID
		self.teamID=teamID

		self.stateDelayedSpell=0

		self.paralyzedByID=0
		self.charmedByID=0
		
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
1: {'className': 'Goblin', 'startHP': 1, 'maxHP': 2, 'attackDamage': 1, 'attackType': 'Physical', 'attacksAll': 0}, 
2: {'className': 'Ogre', 'startHP': 2, 'maxHP': 3, 'attackDamage': 2, 'attackType': 'Physical', 'attacksAll': 0}, 
3: {'className': 'Troll', 'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Physical', 'attacksAll': 0}, 
4: {'className': 'Giant', 'startHP': 4, 'maxHP': 5, 'attackDamage': 4, 'attackType': 'Physical', 'attacksAll': 0},
5: {'className': 'Fire Elemental', 'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Fire', 'attacksAll': 1}, 
6: {'className': 'Ice Elemental', 'startHP': 3, 'maxHP': 4, 'attackDamage': 3, 'attackType': 'Ice', 'attacksAll': 1}
}
		if monsterType not in self.monsterTypes:
			return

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

		actorType=2 # monster
		monsterName=self.generateMonsterName(monsterType)
		WarlocksActor.__init__(self,actorType,monsterName,self.monsterTypes[monsterType]['startHP'],self.monsterTypes[monsterType]['maxHP'])	

		#TODO move this to settings?
		match monsterType:
			case 1 | 2 | 3 | 4: # Goblin | Ogre | Troll | Giant
				#self.attacksAll=0
				pass
			case 5: # Fire Elemental
				#self.attacksAll=1
				self.statuses['ResistHeat']=9999
			case 6: # Ice Elemental
				#self.attacksAll=1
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

	def setDestroyNow():
		self.isAlive=0

	def setDestroyBeforeAttack():
		self.destroyBeforeAttack=1

	def setDestroyEOT():
		self.destroyEOT=1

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
		#self.monsterCount=0
		self.monsterList=[]

	def getNextMonsterID(self):
		return 100+len(self.monsterList)+1

	def addMonster(self,controllerID,monsterType,summonerID,summonerHandID,summonTurn,attackID):
		newMonster=WarlocksMonster(controllerID,monsterType,summonerID,summonerHandID,summonTurn)
		if not newMonster:
			return #TODO error monster not created
		#self.monsterCount+=1
		newMonster.attackID=attackID
		newMonster.setIDs(self.getNextMonsterID())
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

	def getMonsterByType(self,type,searchAliveOnly=1):
		l=[]
		for m in matchMonsters.monsterList:
			if m.monsterType==type:
				if searchAliveOnly:
					if m.isAlive==1:
						l.append(m.ID)
					else:
						break
				else:
					l.append(m.ID)					
		return l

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

	def setDestroyBeforeAttackByID(self,ID):
		for m in self.monsterList:
			if m.isAlive and m.ID==ID:
				m.destroyBeforeAttack=1
				break

	def setDestroyEOTByID(self,ID):
		for m in self.monsterList:
			if m.isAlive and m.ID==ID:
				m.destroyEOT=1
				break

	def destroyMonstersBeforeAttack(self):
		for m in self.monsterList:
			if m.isAlive and m.destroyBeforeAttack:
				m.isAlive=0

	def destroyMonstersEOT(self):
		for m in self.monsterList:
			if m.isAlive and m.destroyEOT:
				m.isAlive=0

	def giveAttackOrders(self,playerOrders):

		for participantID in playerOrders:
			if playerOrders[participantID]['attackOrders']:
				for ID in playerOrders[participantID]['attackOrders']:
					if ID>100: #order to existing monster
						m=self.getMonsterByID(ID)
					elif 10<ID<100: #order to a hand
						m=self.getMonsterByTurnAndHand(currentTurn,ID)
					if m and m.controllerID==participantID:
						m.attackID=playerOrders[participantID]['attackOrders'][ID]
						controller=matchParticipants.getParticipantByID(m.controllerID)
						target=getActorByID(m.attackID)
						log(controller.name+" orders " + m.name + " to attack " + target.name)

	def attackAction(self, a, d): #attacker,defender

		if a.statuses['Paralysis']>0:
			log(a.name+" can't move to attack.")
			return
		if a.statuses['Amnesia']>0:
			log(a.name+" forgets to attack anyone.")
			return
		if a.statuses['Fear']>0:
			log(a.name+" is too scared to attack.")
			return
		if a.statuses['Maladroitness']>0:
			log(a.name+" tries to attack, but trips on its feet.")
			return

		if a.attackType=='Fire': 
			if d.statuses['ResistHeat']>0:
				log(d.name+" basks in the fiery heat.")
			elif d.statuses['PShield']>0:
				log(d.name+"'s shield keeps the "+a.name+' at bay.')
			else:	
				d.decreaseHP(a.attackDamage)
				log(d.name+" is burnt for "+str(a.attackDamage)+" damage.")
		elif a.attackType=='Ice': 
			if d.statuses['ResistCold']>0:
				log(d.name+" enjoys the icy chill.")
			elif d.statuses['PShield']>0:
				log(d.name+"'s shield keeps the "+a.name+' at bay.')
			else:	
				d.decreaseHP(a.attackDamage)
				log(d.name+" is frozen for "+str(a.attackDamage)+" damage.")
		elif a.attackType=='Physical': 
			if d.statuses['PShield']>0:
				log(a.name+" attacks "+d.name+', but is deflected by a shield.')
			else:	
				d.decreaseHP(a.attackDamage)
				log(a.name+" attacks "+d.name+" for "+str(a.attackDamage)+" damage.")

	def attackPhase(self):

		for m in self.monsterList:
			if m.isAlive:
				if m.attacksAll:
					for p in matchParticipants.participantList:
						if p.isAlive:
							self.attackAction(m,p)
					for mm in self.monsterList:
						if mm.isAlive:
							self.attackAction(m,mm)
				elif m.attackID>0:
					target=matchParticipants.getParticipantByID(m.attackID)
					if not target:
						target=matchMonsters.getMonsterByID(m.attackID)
					if not target:
						target=matchMonsters.getMonsterByTurnAndHand(currentTurn,m.attackID)
					if not target:
						m.attackID=0
					if m.statuses['Blindness']>0:
						log(m.name+' attacks '+target.name+' but misses due to Blindness.')
					elif  target.statuses['Invisibility']>0:
						log(m.name+' attacks '+target.name+' but misses due to Invisibility.')
					else:
						self.attackAction(m,target)
				else:
					log(m.name+' wanders around aimlessly.')


def getActorByID(actorID):
	target=0
	if 1<=actorID<=8:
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
{'controllerID': 1, 'monsterType': 2, 'summonerID': 1, 'summonerHandID': 11, 'summonTurn': 4, 'attackID': 2},
{'controllerID': 2, 'monsterType': 1, 'summonerID': 2, 'summonerHandID': 22, 'summonTurn': 3, 'attackID': 1}
]
	for c in matchCreaturesInit:
		matchMonsters.addMonster(c['controllerID'], c['monsterType'], c['summonerID'], c['summonerHandID'], c['summonTurn'], c['attackID'])

def tmpPrintMatchActorsStatus():
	for p in matchParticipants.participantList:
		if p.isAlive:
			p.printParticipantStatus()
	for m in matchMonsters.monsterList:
		if m.isAlive:
			m.printMonsterStatus()

def tmpMakeTurn():

	ordersTurn = {
1: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 1,
	'gesturesLH': 'DDDDSFW', #consider gesture orders parsed and attached for now
	'gesturesRH': 'DDDDDDD',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': 1,
	'orderTargetRH': -1,
	'castDelayedSpell': 0,
	'attackOrders': {11: 101, 12:-1, 101:2}

},
2: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 2,
	'gesturesLH': 'DDCDSWD', #consider gesture orders parsed and attached for now
	'gesturesRH': 'DSCDDDD',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': 101,
	'orderTargetRH': -1,
	'castDelayedSpell': 0,
	'attackOrders': {21: -1, 22: -1}
}
}

	currentSpellBook=WarlocksSpellBook()

	spellStack=WarlocksSpellStack()

	#global aliveOpponentsMatchIDs

	for participantID in ordersTurn:
		#aliveOpponentsMatchIDs=matchParticipants.getAliveOpponentsIDs(participantID)
		matchedSpells=currentSpellBook.matchSpellPattern(ordersTurn[participantID]['gesturesLH'],ordersTurn[participantID]['gesturesRH'])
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

	#spellStack.printAllSpellsCastText()

	spellStack.cast(currentSpellBook)

	spellStack.checksBeforeResolution(currentSpellBook)

	spellStack.resolve(currentSpellBook)

	currentSpellBook.checksAfterResolution()

	matchMonsters.destroyMonstersBeforeAttack()

	matchMonsters.giveAttackOrders(ordersTurn)

	matchMonsters.attackPhase()

	currentSpellBook.checksAfterCombat()

	matchMonsters.destroyMonstersEOT()

def dprint(*args):
	print('!',*args)

matchParticipants=WarlocksParticipants()
matchMonsters=WarlocksMonsters()

aliveParticipantsIDs=[]
aliveParticipantsHandsIDs=[]
aliveMonstersIDs=[]
aliveTargetsIDs=[]
#aliveOpponentsMatchIDs=[]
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
