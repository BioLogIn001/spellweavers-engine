from class_warlocks_actor import WarlocksMatchData, WarlocksMonster
from class_spell import SpellStack
import random
from functions_output import *

class WarlocksSpellStack(SpellStack):
	def __init__(self):
		SpellStack.__init__(self)

	def cast(self,matchSpellBook,matchData,currentTurn):

		for spell in self.stack:
			for d in matchSpellBook.spellDefinitions:
				if spell.ID==d['ID']:
					funcName=getattr(self,'cast'+d['funcName'])
					funcName(spell,matchData,currentTurn)
					break

	def resolve(self,matchSpellBook,matchData,currentTurn):

		for spell in self.stack:
			if spell.resolve==1:
				for d in matchSpellBook.spellDefinitions:
					if spell.ID==d['ID']:
						funcName=getattr(self,'resolve'+d['funcName'])
						funcName(spell,matchData,currentTurn)
						break

	def spellSelectTarget(self,orderTargetID,spellDefaultTarget,participantID,matchData):
		
		targetID=-1
		if orderTargetID==0:
			targetID=0 # target at nobody
		elif (orderTargetID>0) and (orderTargetID in matchData.getListOfTargetsIDs()):
			targetID=orderTargetID # target at player with this ID
		elif spellDefaultTarget == 'self':
			targetID=participantID # target at self
		elif spellDefaultTarget == 'opponent':
			targetOptions=matchData.getListOfOpponentsIDs(participantID) # target at a random target
			targetID=random.choice(targetOptions) # target at a random target
		else: # castSpellLH.defaulTarget == 'nobody':
			targetID=0 # target at nobody
		return targetID

	def selectSpellsForStack(self,playerOrders,matchData,currentTurn):

		castSpellLH=None
		castSpellRH=None
		castSpellBH=None

		if playerOrders['orderSpellLH']>0:
			castSpellLH=self.searchSpellSetByID(1,playerOrders['orderSpellLH'],playerOrders['participantID'])
			if castSpellLH:
				castSpellLH.usedHand=1

		if playerOrders['orderSpellRH']>0:
			castSpellRH=self.searchSpellSetByID(2,playerOrders['orderSpellRH'],playerOrders['participantID'])
			if castSpellRH:
				castSpellRH.usedHand=2

		if (not castSpellLH) and (not castSpellRH): # check if we can cast a spell from both hands
			castSpellBH=self.searchSpellSetByLength(1,castSpellBH,2,playerOrders['participantID'])
			if castSpellBH:
				castSpellBH.usedHand=1
			castSpellBH2=self.searchSpellSetByLength(2,castSpellBH,2,playerOrders['participantID'])
			if castSpellBH2 and (castSpellBH!=castSpellBH2):
				castSpellBH=castSpellBH2
				castSpellBH.usedHand=2

		if (not castSpellBH) and (not castSpellLH): # we cannot cast anything from BH and nothing pre-selected for LH
			castSpellLH=self.searchSpellSetByLength(1,castSpellLH,1,playerOrders['participantID'])
			if castSpellLH:
				castSpellLH.usedHand=1

		if (not castSpellBH) and (not castSpellRH):  # we cannot cast anything from BH and nothing pre-selected for RH
			castSpellRH=self.searchSpellSetByLength(2,castSpellRH,1,playerOrders['participantID'])
			if castSpellRH:
				castSpellRH.usedHand=2

		if castSpellLH:
			castSpellLH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellLH.defaultTarget, playerOrders['participantID'], matchData)
			castSpellLH.casterID = playerOrders['participantID']
			castSpellLH.castTurn = currentTurn
			caster=matchData.getParticipantByID(castSpellLH.casterID)
			#TODO replace [10,12,26,27,28,29] with .getIDsOfSpellsThatCanBeMadePermanent or something
			if (castSpellLH.ID in [10,12,26,27,28,29]) and (caster.statuses['Permanency']>0) and ('makeLHSpellPermanent' in playerOrders):
				castSpellLH.duration=9999
				caster.statuses['Permanency']=0
				matchData.addLogEntry(p.ID,7,'effectPermanency',name=caster.name)
				#log(caster.name+' attempts to make the spell permanent!')
			if (caster.statuses['DelayEffect']>0) and ('storeLHSpell' in playerOrders):
				caster.stateDelayedSpell=castSpellLH
				caster.statuses['DelayEffect']=0
				matchData.addLogEntry(p.ID,7,'effectDelaySpell',name=caster.name)
				#log(caster.name+' banks a spell for later.')
			else:
				self.add(castSpellLH)

		if castSpellRH:
			castSpellRH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellRH.defaultTarget, playerOrders['participantID'], matchData)
			castSpellRH.casterID = playerOrders['participantID']
			castSpellRH.castTurn = currentTurn
			caster=matchData.getParticipantByID(castSpellRH.casterID)
			if (castSpellRH.ID in [10,12,26,27,28,29]) and (caster.statuses['Permanency']>0) and ('makeRHSpellPermanent' in playerOrders):
				castSpellRH.duration=9999
				caster.statuses['Permanency']=0
				matchData.addLogEntry(p.ID,7,'effectPermanency',name=caster.name)
				#log(caster.name+' attempts to make the spell permanent!')
			if (caster.statuses['DelayEffect']>0) and ('storeRHSpell' in playerOrders):
				caster.stateDelayedSpell=castSpellRH
				caster.statuses['DelayEffect']=0
				matchData.addLogEntry(p.ID,7,'effectDelaySpell',name=caster.name)
				#log(caster.name+' banks a spell for later.')
			else:
				self.add(castSpellRH)

		if castSpellBH:
			caster=matchData.getParticipantByID(castSpellBH.casterID)
			if castSpellBH.usedHand==1:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellBH.defaultTarget, playerOrders['participantID'], matchData)
				if (castSpellBH.ID in [10,12,26,27,28,29]) and (caster.statuses['Permanency']>0) and ('makeLHSpellPermanent' in playerOrders):
					castSpellBH.duration=9999
					caster.statuses['Permanency']=0
					matchData.addLogEntry(p.ID,7,'effectPermanency',name=caster.name)
					#log(caster.name+' attempts to make the spell permanent!')
			if castSpellBH.usedHand==2:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellBH.defaultTarget, playerOrders['participantID'], matchData)
				if (castSpellBH.ID in [10,12,26,27,28,29]) and (caster.statuses['Permanency']>0) and ('makeRHSpellPermanent' in playerOrders):
					castSpellBH.duration=9999
					caster.statuses['Permanency']=0
					matchData.addLogEntry(p.ID,7,'effectPermanency',name=caster.name)
					#log(caster.name+' attempts to make the spell permanent!')
			castSpellBH.casterID = playerOrders['participantID']
			castSpellBH.castTurn = currentTurn

			if (caster.statuses['DelayEffect']>0) and (castSpellBH.usedHand==1) and ('storeLHSpell' in playerOrders):
				caster.stateDelayedSpell=castSpellBH
				caster.statuses['DelayEffect']=0
				matchData.addLogEntry(p.ID,7,'effectDelaySpell',name=caster.name)
				#log(caster.name+' banks a spell for later.')
			elif (caster.statuses['DelayEffect']>0) and (castSpellBH.usedHand==2) and ('storeRHSpell' in playerOrders):
				caster.stateDelayedSpell=castSpellBH
				caster.statuses['DelayEffect']=0
				matchData.addLogEntry(p.ID,7,'effectDelaySpell',name=caster.name)
				#log(caster.name+' banks a spell for later.')
			else:
				self.add(castSpellBH)

	def checksBeforeResolution(self,matchSpellBook,matchData):

		for p in matchData.participantList: #checking multiple mindspells on participants
			if p.isAlive and p.stateMindSpellsThisTurn>1:
				p.removeMindSpells()
				for s in self.stack:
					#TODO replace [15,16,17,18,19,20] with .getIDsOfMindSpells or something
					if s.targetID==p.ID and s.resolve==1 and s.ID in [15,16,17,18,19,20]:
						s.resolve=0
				matchData.addLogEntry(p.ID,6,'effectMindSpellCancel',targetname=p.name)
				#log(p.name+" shakes his head and regains control, as enchantments cancel each other out.")
		for m in matchData.monsterList: #checking multiple mindspells on monsters
			if m.isAlive and m.stateMindSpellsThisTurn>1:
				m.removeMindSpells()
				for s in self.stack:
					if s.targetID==m.ID and s.resolve==1 and s.ID in [15,16,17,18,19,20]:
						s.resolve=0
				matchData.addLogEntry(p.ID,6,'effectMindSpellCancel',targetname=m.name)
				#log(m.name+" shakes his head and regains control, as enchantments cancel each other out.")

		fireStormsThisTurn=0
		iceStormsThisTurn=0
		for p in matchData.participantList:
			if p.isAlive:
				fireStormsThisTurn+=p.stateFireStormsThisTurn
				iceStormsThisTurn+=p.stateIceStormsThisTurn
		fireElementalIDs=matchData.getListOfMonstersByType(5)
		fireElementalExists=len(fireElementalIDs)
		iceElementalIDs=matchData.getListOfMonstersByType(6)
		iceElementalExists=len(iceElementalIDs)
		if fireStormsThisTurn:
			if iceStormsThisTurn:
				for s in self.stack:
					#TODO replace [39,40] with .getIDsOfStormSpells or something
					if s.resolve==1 and s.ID in [39,40]:
						s.resolve=0
				matchData.addLogEntry(p.ID,10,'effectFireStormIceStormCancel')
				#log("Fire and Ice storms cancel each other out, leaving just a gentle breeze.")
			if iceElementalExists:
				for s in self.stack:
					#TODO replace [39] with .getIDsOfFireStormSpells or something
					if s.resolve==1 and s.ID in [39]:
						s.resolve=0
				for e in iceElementalIDs:
					matchData.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectFireStormIceElementalCancel')
				#log("Ice Elemental melts, calming and cooling the Fire Storm.")
			if fireElementalExists:
				for e in fireElementalIDs:
					matchData.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectElementalAbsorbedByStorm',name=e.name)
				#log("The Fire Elemental flies away with the storm.")

		if iceStormsThisTurn:
			#if fireStormsThisTurn:
			#	for s in self.stack:
			#		if s.resolve==1 and s.ID in [39,40]:
			#			s.resolve=0
			#	log("Fire and Ice storms cancel each other out, leaving just a gentle breeze.")
			if fireElementalExists:
				for s in self.stack:
					#TODO replace [40] with .getIDsOfIceStormSpells or something
					if s.resolve==1 and s.ID in [40]:
						s.resolve=0
				for e in fireElementalIDs:
					matchData.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectIceStormFireElementalCancel')
				#log("The Fire Elemental melts the oncoming Ice Storm, and is destroyed by the ensuing water.")
			if iceElementalExists:
				for e in iceElementalIDs:
					matchData.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectElementalAbsorbedByStorm',name=e.name)
				#log("The Ice Elemental flies away with the storm.")

	#TODO consider how perm mindspell works and how a new cast overwrites cast length
	# also perm para + once para should clear for 1 turn, same for other mindspells
	# maybe that warrants a separate set of statuses?

	def checksAfterResolution(self,matchData):

		#if both types of elems present, mark them for death before attacks
		fireElementalIDs=matchData.getListOfMonstersByType(5)
		fireElementalExists=len(fireElementalIDs)
		iceElementalIDs=matchData.getListOfMonstersByType(6)
		iceElementalExists=len(iceElementalIDs)

		if fireElementalExists and iceElementalExists:
			for e in fireElementalIDs:
				matchData.setDestroyBeforeAttackByID(e)
			for e in iceElementalIDs:
				matchData.setDestroyBeforeAttackByID(e)
			matchData.addLogEntry(p.ID,10,'effectFireElementalIceElementalCancel')
			#log("Opposing Elementals destroy each other!")

	def putDelayedSpellOnStack(self,spell):
		#p=matchData.getParticipantByID(participantID)
		#if p.stateDelayedSpell:
		spellStack.add(spell)

	def castSpellDispelMagic(self,spell,matchData,currentTurn):
		
		target = checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced
		spell.resolve = 1

	def resolveSpellDispelMagic(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)

		#spellStack.filter([spell.ID]) #remove spells with ID!=1 from stack
		for s in spellStack.stack:
			#TODO replace [1] with .getIDsOfDispelMagicSpell or something
			if s.ID not in [1]:
				s.resolve=0
		
		for p in matchData.participantList: #remove all effects from all participants
			if p.isAlive:
				p.initStatuses()

		if target: #give Shield to the target
			target.statuses['PShield']=1

		for m in matchData.monsterList: #destroy all monsters EOT
			if m.isAlive:
				m.setDestroyEOT()

		p=matchData.getParticipantByID(spell.casterID)
		#log('All magical effects are erased! All other spells fail!')
		matchData.addLogEntry(p.ID,7,'castDispelMagicResolved')
				
	def castSpellCounterSpell(self,spell,matchData,currentTurn):
		
		target=checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced
		p=matchData.getParticipantByID(spell.casterID)

		if not target: #cast at nobody
			#log('A Counter Spell drifts away aimlessly.')
			matchData.addLogEntry(p.ID,5,'castCounterSpellNobody')
		else: #cast at target
			spell.resolve = 1

	def resolveSpellCounterSpell(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)
		#log(target.name+' is covered by a magical glowing shield.')
		matchData.addLogEntry(p.ID,7,'castCounterSpellResolved',targetname=target.name)
		target.statuses['PShield']=1
		target.statuses['MShield']=1

	def castSpellMagicMirror(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('A Magic Mirror dissipates into the air.')
			matchData.addLogEntry(p.ID,5,'castMagicMirrorNobody')
		elif target.statuses['MShield']>0:
			#log(target.name+"'s Magic Mirror is absorbed into a glow.")
			matchData.addLogEntry(p.ID,10,'castMagicMirrorCountered',name=p.name)
		else: #cast at target
			spell.resolve = 1

	def resolveSpellMagicMirror(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)
		#log(target.name+' is covered by a reflective shield.')
		matchData.addLogEntry(p.ID,7,'castMagicMirrorResolved',targetname=target.name)
		target.statuses['MagicMirror']=1

	def castSpellSummonGoblin(self,spell,matchData,currentTurn):

		#monsterType=1
		target=checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn
		p=matchData.getParticipantByID(spell.casterID)

		#TODO here (and for Ogre Trol and Giant) should be check of valid target, if nobody then:
		#matchData.addLogEntry(p.ID,5,'сastSummonMonsterNobody')
		if target.statuses['MShield']>0:
			#log(caster.name+"'s Goblin is absorbed into a Counterspell glow.")
			matchData.addLogEntry(p.ID,10,'castSummonMonsterCountered',name=p.name,targetname=spell.name)
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonGoblin(self,spell,matchData,currentTurn):

		monsterType=1
		self.resolveSpellSummonMonster(spell,monsterType,matchData)

	def castSpellSummonOgre(self,spell,matchData,currentTurn):

		#monsterType=2
		target=checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn
		p=matchData.getParticipantByID(spell.casterID)

		if target.statuses['MShield']>0:
			#log(caster.name+"'s Ogre is absorbed into a Counterspell glow.")
			matchData.addLogEntry(p.ID,10,'castSummonMonsterCountered',name=p.name,targetname=spell.name)
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonOgre(self,spell,matchData,currentTurn):

		monsterType=2
		self.resolveSpellSummonMonster(spell,monsterType,matchData)

	def castSpellSummonTroll(self,spell,matchData,currentTurn):
		
		#monsterType=3
		target=checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn
		p=matchData.getParticipantByID(spell.casterID)

		if target.statuses['MShield']>0:
			#log(caster.name+"'s Troll is absorbed into a Counterspell glow.")
			matchData.addLogEntry(p.ID,10,'castSummonMonsterCountered',name=p.name,targetname=spell.name)
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonTroll(self,spell,matchData,currentTurn):

		monsterType=3
		self.resolveSpellSummonMonster(spell,monsterType,matchData)

	def castSpellSummonGiant(self,spell,matchData,currentTurn):
		
		#monsterType=4
		target=checkSpellTarget(spell,matchData,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn
		p=matchData.getParticipantByID(spell.casterID)

		if target.statuses['MShield']>0:
			#log(caster.name+"'s Giant is absorbed into a Counterspell glow.")
			matchData.addLogEntry(p.ID,10,'castSummonMonsterCountered',name=p.name,targetname=spell.name)
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonGiant(self,spell,matchData,currentTurn):

		monsterType=4
		self.resolveSpellSummonMonster(spell,monsterType,matchData)

	def castSpellSummonFireElemental(self,spell,matchData,currentTurn):
		
		spell.resolve=1

	def resolveSpellSummonFireElemental(self,spell,matchData,currentTurn):

		monsterType=5
		self.resolveSpellSummonMonster(spell,monsterType,matchData)

	def castSpellSummonIceElemental(self,spell,matchData,currentTurn):

		spell.resolve=1
		
	def resolveSpellSummonIceElemental(self,spell,matchData,currentTurn):

		monsterType=6
		self.resolveSpellSummonMonster(spell,monsterType,matchData)

	def resolveSpellSummonMonster(self,spell,monsterType,matchData):
		
		#spell.printSpellDataTmp()
		newMonster=WarlocksMonster(spell.casterID,monsterType,spell.casterID,spell.casterID*10+spell.usedHand,spell.castTurn)
		p=matchData.getParticipantByID(spell.casterID)

		if monsterType in [1,2,3,4]:
		
			target=matchData.getActorByID(spell.targetID)

			if target.type==1: #player
				newMonster.controllerID=target.ID
			elif target.type==2: #monster
				newMonster.controllerID=target.controllerID
			monsterID=matchData.getNextMonsterID()
			newMonster.setIDs(monsterID)

			orderedtargetID=-1
			if orderedtargetID==-1:
				orderedtargetID=random.choice(matchData.getListOfOpponentsIDs(spell.casterID))
			newMonster.attackID=orderedtargetID

			matchData.monsterList.append(newMonster)
			#aliveMonstersIDs.append(newMonster.ID)
			#log(newMonster.name+' is summoned to serve '+caster.name+'.')
			matchData.addLogEntry(p.ID,3,'castSummonMonsterResolved',name=p.name,targetname=newMonster.name)
	
		elif monsterType in [5,6]:
		
			target=None
			spell.targetID=0
			newMonster.controllerID=spell.casterID

			fireElementalIDs=matchData.getMonsterByType(5)
			fireElementalExists=len(fireElementalIDs)
			iceElementalIDs=matchData.getMonsterByType(6)
			iceElementalExists=len(iceElementalIDs)

			#remove previous elem of the same type right now
			if monsterType==5:
				if fireElementalExists: #there are previous fire elems
					for e in fireElementalIDs:
						matchData.setDestroyNow(e)
					#log('Fire Elementals merge into one.')
					matchData.addLogEntry(p.ID,6,'effectFireElementalsMerge')
			if monsterType==6:
				if iceElementalExists: #there are previous fire elems
					for e in iceElementalIDs:
						matchData.setDestroyNow(e)
					#log('Ice Elementals merge into one.')
					matchData.addLogEntry(p.ID,6,'effectIceElementalsMerge')

			monsterID=matchData.getNextMonsterID()
			newMonster.setIDs(monsterID)
			matchData.monsterList.append(newMonster)
			aliveMonstersIDs.append(newMonster.ID)
			if monsterType==5:
				#log('A Fire Elemental appears in a furious roar of flame!')
				matchData.addLogEntry(p.ID,4,'castFireElementalResolved')
			elif monsterType==6:
				#log('An Ice Elemental appears in a sudden rush of arctic wind!')
				matchData.addLogEntry(p.ID,4,'castIceElementalResolved')
			
	def castSpellHaste(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castHasteNobody')
		elif target.statuses['MShield']>0:
			#log(target.name+' shield sparkles rapidly for a moment.')
			matchData.addLogEntry(p.ID,10,'castHasteCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellHaste(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.statuses['Haste']<9999:
			target.statuses['Haste']=spell.duration
			#log(target.name+' speeds up!')
			matchData.addLogEntry(p.ID,7,'castHasteResolved',targetname=target.name)

	def castSpellTimeStop(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castTimeStopNobody')
		elif target.statuses['MShield']>0:
			#log(target.name+' shield looks thicker for a moment, then fades back.')
			matchData.addLogEntry(p.ID,10,'castTimeStopCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellTimeStop(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.statuses['TimeStop']=1
		#log(target.name+' flickers out of time!')
		matchData.addLogEntry(p.ID,7,'castTimeStopResolved',targetname=target.name)

	def castSpellProtection(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castProtectionNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield looks momentarily more solid.")
			matchData.addLogEntry(p.ID,10,'castProtectionCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellProtection(self,spell,matchData,currentTurn):
		
		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.statuses['PShield']<9999:
			target.statuses['PShield']=spell.duration
			#log(target.name+' is surrounded by a thick shimmering shield.')
			matchData.addLogEntry(p.ID,7,'castProtectionResolved',targetname=target.name)

	def castSpellResistHeat(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castResistHeatNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"s shield looks thicker for a moment, then fades back.")
			matchData.addLogEntry(p.ID,10,'castResistHeatCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellResistHeat(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==2 and target.monsterType==5:
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			#log('Fire Elemental is destroyed by a Resist Heat spell.')
			matchData.addLogEntry(p.ID,6,'castResistHeatDestroysFireElemental')
			#pass
		else:
			target.statuses['ResistHeat']=spell.duration
			#log(target.name+' is covered in a coat of sparkling frost.')
			matchData.addLogEntry(p.ID,7,'castResistHeatResolved',targetname=target.name)

	def castSpellResistCold(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castResistColdNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"s shield looks thicker for a moment, then fades back.")
			matchData.addLogEntry(p.ID,10,'castResistColdCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellResistCold(self,spell,matchData,currentTurn):
		
		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==2 and target.monsterType==6:
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			#log('Ice Elemental is destroyed by a Resist Cold spell.')
			matchData.addLogEntry(p.ID,6,'castResistColdDestroysIceElemental')
			#pass
		else:
			target.statuses['ResistCold']=spell.duration
			#log(target.name+' is covered by a warm glow.')
			matchData.addLogEntry(p.ID,7,'castResistColdResolved',targetname=target.name)

	def castSpellMindSpell(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
			matchData.addLogEntry(p.ID,5,'castMindSpellNobody')
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield blurs for a moment.")
			matchData.addLogEntry(p.ID,10,'castMindSpellCountered',targetname=target.name)
		elif target.affectedByPermanentMindspell():
			#log('The permanent mindspell on '+target.name+' overrides the Paralysis effect.')
			matchData.addLogEntry(p.ID,6,'castMindSpellOverridenByPermanent',targetname=target.name,spellname=spell.name)
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def castSpellParalysis(self,spell,matchData,currentTurn):

		self.castSpellMindSpell(spell,matchData,currentTurn)

	def resolveSpellParalysis(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.statuses['Paralysis']=spell.duration
		target.paralyzedByID=caster.ID
		#log(target.name+"'s hands start to stiffen.")
		matchData.addLogEntry(p.ID,8,'castParalysisResolved',targetname=target.name)

	def castSpellAmnesia(self,spell,matchData,currentTurn):

		self.castSpellMindSpell(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
			matchData.addLogEntry(p.ID,5,'castMindSpellNobody')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Amnesia effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1
		'''

	def resolveSpellAmnesia(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.statuses['Amnesia']=spell.duration
		#log(target.name+" starts to look blank.")
		matchData.addLogEntry(p.ID,8,'castAmnesiaResolved',targetname=target.name)

	def castSpellFear(self,spell,matchData,currentTurn):

		self.castSpellMindSpell(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Fear effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1
		'''

	def resolveSpellFear(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.statuses['Fear']=spell.duration
		#log(target.name+" cringes in fear.")
		matchData.addLogEntry(p.ID,8,'castFearResolved',targetname=target.name)

	def castSpellMaladroitness(self,spell,matchData,currentTurn):

		self.castSpellMindSpell(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Maladroitness effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1
		'''

	def resolveSpellMaladroitness(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.statuses['Maladroitness']=spell.duration
		#log(target.name+" starts to lose coordination.")
		matchData.addLogEntry(p.ID,8,'castMaladroitnessResolved',targetname=target.name)

	def castSpellCharmMonster(self,spell,matchData,currentTurn):

		self.castSpellMindSpell(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Charm Monster effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1
		'''

	def resolveSpellCharmMonster(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.actorType==1: #participant
			#log(target.name+" ignores "+caster.name+"'s appeal to his baser instincts.")
			matchData.addLogEntry(p.ID,8,'castCharmMonsterWrongTargetType',targetname=target.name,name=p.name)
		else:
			target.controllerID=caster.ID
			#log(target.name+" looks, glassy-eyed, at "+caster.name+".")
			matchData.addLogEntry(p.ID,8,'castCharmMonsterResolved',targetname=target.name,name=p.name)

	def castSpellCharmPerson(self,spell,matchData,currentTurn):

		self.castSpellMindSpell(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Charm Person effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1
		'''

	def resolveSpellCharmPerson(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.actorType==2: #monster
			#log(target.name+" appears unaffected by "+caster.name+"'s intellectual charms.")
			matchData.addLogEntry(p.ID,8,'castCharmPersonWrongTargetType',targetname=target.name,name=p.name)
		else:
			target.stateMindSpellsThisTurn+=1
			target.statuses['CharmPerson']=1
			target.charmedByID=caster.ID
			target.controllerID=caster.ID
			#log(target.name+" looks intrigued by "+caster.name+".")
			matchData.addLogEntry(p.ID,8,'castCharmPersonResolved',targetname=target.name,name=p.name)

	def castSpellSickness(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castSicknessNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield turns a greenish hue for a moment.")
			matchData.addLogEntry(p.ID,10,'castSicknessCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellSickness(self,spell,matchData,currentTurn,sicknessType):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			target.statuses[sicknessType]=1
			#TODO move log to EOT effects?
			#log(target.name+' starts coughing up blood.')
			matchData.addLogEntry(p.ID,9,'effectSickness1',targetname=target.name)
		else:
			target.statuses[sicknessType]=spell.duration
			#TODO move log to EOT effects?
			#log(target.name+" starts to look sick.")
			matchData.addLogEntry(p.ID,9,'castSicknessResolved',targetname=target.name)

	def castSpellDisease(self,spell,matchData,currentTurn):

		self.castSpellSickness(spell,matchData,currentTurn)

	def resolveSpellDisease(self,spell,matchData,currentTurn):

		sicknessType='Disease'
		self.resolveSpellSickness(spell,matchData,currentTurn,sicknessType)
		'''
		target=matchData.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			target.statuses['Disease']=1
			#TODO move log to EOT effects?
			#log(target.name+' starts coughing up blood.')
			matchData.addLogEntry(p.ID,9,'effectSickness1',targetname=target.name)
		else:
			target.statuses['Disease']=spell.duration
			#TODO move log to EOT effects?
			#log(target.name+" starts to look sick.")
			matchData.addLogEntry(p.ID,9,'castSicknessResolved',targetname=target.name)
		'''

	def castSpellPoison(self,spell,matchData,currentTurn):

		self.castSpellSickness(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castSicknessNobody')
			#pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1
		'''

	def resolveSpellPoison(self,spell,matchData,currentTurn):

		sicknessType='Poison'
		self.resolveSpellSickness(spell,matchData,currentTurn,sicknessType)
		'''
		target=matchData.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			target.statuses['Poison']=1
			#TODO move log to EOT effects?
			#log(target.name+' starts coughing up blood.')
			matchData.addLogEntry(p.ID,9,'effectSickness1',targetname=target.name)
		else:
			target.statuses['Poison']=spell.duration
			#TODO move log to EOT effects?
			#log(target.name+" starts to look sick.")
			matchData.addLogEntry(p.ID,9,'castSicknessResolved',targetname=target.name)
		'''

	def castSpellCureWounds(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castCureWoundsNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log("Tiny holes in "+target.name+"'s shield are sealed up.")
			matchData.addLogEntry(p.ID,10,'castCureWoundsCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellCureWounds(self,spell,matchData,currentTurn,healAmount):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.increaseHP(healAmount)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		#log(target.name+" is healed.")
		matchData.addLogEntry(p.ID,7,'castCureWoundsResolved',targetname=target.name)

	def castSpellCureLightWounds(self,spell,matchData,currentTurn):

		self.castSpellCureWounds(spell,matchData,currentTurn)

	def resolveSpellCureLightWounds(self,spell,matchData,currentTurn):

		healAmount=1
		self.resolveSpellCureWounds(spell,matchData,currentTurn,healAmount)
		'''
		target=matchData.getActorByID(spell.targetID)
		target.increaseHP(1)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		log(target.name+" is healed.")
		'''

	def castSpellCureHeavyWounds(self,spell,matchData,currentTurn):

		self.castSpellCureWounds(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1
		'''

	def resolveSpellCureHeavyWounds(self,spell,matchData,currentTurn):

		healAmount=2
		self.resolveSpellCureWounds(spell,matchData,currentTurn,healAmount)
		'''
		target=matchData.getActorByID(spell.targetID)
		target.increaseHP(2)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		target.statuses['Disease']=0
		log(target.name+" is healed.")
		'''

	def castSpellAntiSpell(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castAntiSpellNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield fizzles slightly.")
			matchData.addLogEntry(p.ID,10,'castAntiSpellCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellAntiSpell(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==1: #participant
			target.statuses['AntiSpell']=1
			#log(target.name+"'s half-done spells fizzle and die.")
			matchData.addLogEntry(p.ID,8,'castAntiSpellResolved',targetname=target.name)

	def castSpellBlindness(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castBlindnessNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield disappears for a moment.")
			matchData.addLogEntry(p.ID,10,'castBlindnessCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellBlindness(self,spell,matchData,currentTurn):

		#TODO invis and blind now turn on immediately, but they should take effect EOT
		#MurOllavan's eyes are covered with scales!
		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==1 and target.statuses['Blindness']<9999: #participant
			target.statuses['Blindness']=spell.duration
			#log("Scales start to grow over "+target.name+"'s eyes!")
			matchData.addLogEntry(p.ID,8,'castBlindnessResolved',targetname=target.name)
		elif target.type==2: #monster
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			#log(target.name+" is hit by a Blindness spell, and is annihilated by the magical overload.")
			matchData.addLogEntry(p.ID,11,'castBlindnessResolvedMonster',targetname=target.name)

	def castSpellInvisibility(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castInvisibilityNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield disappears for a moment.")
			matchData.addLogEntry(p.ID,10,'castInvisibilityCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellInvisibility(self,spell,matchData,currentTurn):

		#TODO invis and blind now turn on immediately, but they should take effect EOT
		#There is a flash, and BioLogIn disappears!
		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==1 and target.statuses['Invisibility']<9999: #participant
			target.statuses['Invisibility']=spell.duration
			#log(target.name+" begins to shimmer.")
			matchData.addLogEntry(p.ID,8,'castInvisibilityResolved',targetname=target.name)
		elif target.type==2: #monster
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			#log(target.name+" is hit by an Invisibility spell, and is annihilated by the magical overload.")
			matchData.addLogEntry(p.ID,11,'castInvisibilityResolvedMonster',targetname=target.name)

	def castSpellPermanency(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castPermanencyAndDelayNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield intensified momentarily.")
			matchData.addLogEntry(p.ID,10,'castPermanencyAndDelayCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellPermanency(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==1 and target.statuses['Permanency']<9999: #participant
			target.statuses['Permanency']=spell.duration
			#log(target.name+" begins glowing faintly.")
			matchData.addLogEntry(p.ID,7,'castPermanencyAndDelayResolved',targetname=target.name)

	def castSpellDelayEffect(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castPermanencyAndDelayNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"'s shield intensified momentarily.")
			matchData.addLogEntry(p.ID,10,'castPermanencyAndDelayCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellDelayEffect(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==1 and target.statuses['DelayEffect']<9999: #participant
			target.statuses['DelayEffect']=spell.duration
			#log(target.name+" begins glowing faintly.")
			matchData.addLogEntry(p.ID,7,'castPermanencyAndDelayResolved',targetname=target.name)

	def castSpellRemoveEnchantment(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castRemoveEnchantmentNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log(target.name+"s shield flickers, but remains firm.")
			matchData.addLogEntry(p.ID,10,'castRemoveEnchantmentCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellRemoveEnchantment(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.removeEnchantments()
		if target.type==1: #participant
			#log(target.name+"'s surrounding magical energies are grounded.")
			matchData.addLogEntry(p.ID,8,'castRemoveEnchantmentResolved',targetname=target.name)
		elif target.type==2: #monster
			monsterList.setDestroyEOT(spell.targetID)
			#log(target.name+" is hit by Remove Enchantment, and starts coming apart at the seams.")
			matchData.addLogEntry(p.ID,11,'castRemoveEnchantmentResolvedMonster',targetname=target.name)

	def castSpellShield(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('The shimmer of a shield briefly covers the circle, then dissolves.')
			matchData.addLogEntry(p.ID,5,'castShieldNobody')
		elif target.statuses['MShield']>0:
			#log('No text')
			matchData.addLogEntry(p.ID,10,'castShieldCountered')
			#pass
		else:
			spell.resolve = 1

	def resolveSpellShield(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.statuses['PShield']=1
		#log(target.name+" is covered by a shimmering shield.")
		matchData.addLogEntry(p.ID,7,'castShieldResolved')

	def castSpellMagicMissile(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('A magic missile flies off into the distance.')
			matchData.addLogEntry(p.ID,5,'castMagicMissileNobody')
		elif target.statuses['PShield']>0:
			#log("A magic missile bounces off "+target.name+"'s shield.")
			matchData.addLogEntry(p.ID,10,'castMagicMissileCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellMagicMissile(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(1)
		#log(target.name+" is hit by a Magic Missile, for 1 damage.")
		matchData.addLogEntry(p.ID,9,'castMagicMissileResolved',targetname=target.name)

	def castSpellCauseWounds(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castCauseWoundsNobody')
			#pass
		elif target.statuses['MShield']>0:
			#log("Holes open up in "+target.name+"'s shield, but then close up again.")
			matchData.addLogEntry(p.ID,10,'castCauseWoundsCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellCauseWounds(self,spell,matchData,currentTurn,damageAmount):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(damageAmount)
		#log("Wounds appear all over "+target.name+"'s body!")
		matchData.addLogEntry(p.ID,9,'castCauseWoundsResolved',targetname=target.name)

	def castSpellCauseLightWounds(self,spell,matchData,currentTurn):

		self.castSpellCauseWounds(spell,matchData,currentTurn)

	def resolveSpellCauseLightWounds(self,spell,matchData,currentTurn):

		damageAmount=2
		self.resolveSpellCauseWounds(self,spell,matchData,currentTurn,damageAmount)
		'''
		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(2)
		log("Wounds appear all over "+target.name+"'s body!")
		'''

	def castSpellCauseHeavyWounds(self,spell,matchData,currentTurn):

		castSpellCauseWounds(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1
		'''

	def resolveSpellCauseHeavyWounds(self,spell,matchData,currentTurn):

		damageAmount=3
		self.resolveSpellCauseWounds(spell,matchData,currentTurn,damageAmount)
		'''
		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(3)
		log("Wounds appear all over "+target.name+"'s body!")
		'''

	def castSpellFireball(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('A fireball flies into the distance and burns itself out.')
			matchData.addLogEntry(p.ID,5,'castFireballNobody')
		elif target.statuses['MShield']>0:
			#log("A fireball strikes, and flames roar all around "+target.name+"'s shield.")
			matchData.addLogEntry(p.ID,10,'castFireballCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def resolveSpellFireball(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==2 and target.monsterType==6:
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			#log('Ice Elemental is destroyed by a Fireball spell.')
			matchData.addLogEntry(p.ID,11,'castFireballIceElemental')
		elif target.statuses['ResistHeat']==0:
			target.decreaseHP(5)
			#log("A fireball strikes "+target.name+", burning him for 5 damage.")
			matchData.addLogEntry(p.ID,9,'castFireballResolved',targetname=target.name)
		else:
			#log("A fireball strikes, and flames roar around "+target.name+". He stands calmly in the inferno.")
			matchData.addLogEntry(p.ID,7,'castFireballResistHeat',targetname=target.name)

	def castSpellLightningThingie(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('A bolt of lightning arcs to the ground.')
			matchData.addLogEntry(p.ID,5,'castLightningBoltNobody')
		elif target.statuses['MShield']>0:
			#log("Lightning sparks all around "+target.name+"'s shield.")
			matchData.addLogEntry(p.ID,10,'castLightningBoltCountered',targetname=target.name)
		else:
			spell.resolve = 1

	def castSpellLightningBolt(self,spell,matchData,currentTurn):

		self.castSpellLightningThingie(spell,matchData,currentTurn)

	def resolveSpellLightningBolt(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(5)
		#log(target.name+" is hit by a bolt of lightning, for 5 damage.")
		matchData.addLogEntry(p.ID,9,'castLightningBoltResolved',targetname=target.name)

	def castSpellClapOfLightning(self,spell,matchData,currentTurn):

		self.castSpellLightningThingie(spell,matchData,currentTurn)
		'''
		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1
		'''

	def resolveSpellClapOfLightning(self,spell,matchData,currentTurn):

		caster=getActorByID(spell.casterID)
		if caster.stateCastClapOfLightning==0:
			target=matchData.getActorByID(spell.targetID)
			target.decreaseHP(5)
			#log(target.name+" is hit by a bolt of lightning, for 5 damage.")
			matchData.addLogEntry(p.ID,9,'castLightningBoltResolved',targetname=target.name)
			caster.stateCastClapOfLightning+=1
		else:
			#log(target.name+" tries to cast Clap of Lightning, but doesn't have the charge for it.")
			matchData.addLogEntry(p.ID,10,'castClapOfLightningFizzle',name=caster.name)

	def castSpellFingerOfDeath(self,spell,matchData,currentTurn):

		target=checkSpellTarget(spell,matchData,currentTurn,1,1,1,1,1,1)
		p=matchData.getParticipantByID(spell.casterID)

		if not target:
			#log('No text')
			matchData.addLogEntry(p.ID,5,'castFingerOfDeathNobody')
			#pass
		else:
			spell.resolve = 1

	def resolveSpellFingerOfDeath(self,spell,matchData,currentTurn):

		target=matchData.getActorByID(spell.targetID)
		p=matchData.getParticipantByID(spell.casterID)

		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
		elif target.type==1:
			participantList.setDestroyEOT(spell.targetID)
		#log(target.name+" is touched with the Finger of Death.")
		matchData.addLogEntry(p.ID,9,'castFingerOfDeathResolved',targetname=target.name)		

	def castSpellFireStorm(self,spell,matchData,currentTurn):

		spell.resolve = 1
		caster=matchData.getParticipantByID(spell.casterID)
		caster.stateFireStormsThisTurn+=1

	def resolveSpellFireStorm(self,spell,matchData,currentTurn):

		caster=matchData.getParticipantByID(spell.casterID)
		#log("A Fire Storm rages through the circle!")
		matchData.addLogEntry(caster.ID,9,'castFireStormResolved')
		for p in matchData.participantList:
			if p.isAlive:
				if p.statuses['ResistHeat']>0:
					#log(p.name+" basks in the heat of the Fire Storm.")
					matchData.addLogEntry(caster.ID,9,'effectResistFire',name=p.name)
				else:	
					p.decreaseHP(5)
					#log(p.name+" is burnt in the raging Fire Storm, for 5 damage.")
					matchData.addLogEntry(caster.ID,9,'effectFireStormDamaged',targetname=p.name)		
		for m in matchData.monsterList:
			if m.isAlive:
				if m.statuses['ResistHeat']>0:
					#log(m.name+" basks in the heat of the Fire Storm.")
					matchData.addLogEntry(caster.ID,9,'effectResistFire',name=m.name)
				else:	
					m.decreaseHP(5)
					#log(m.name+" is burnt in the raging Fire Storm, for 5 damage.")
					matchData.addLogEntry(caster.ID,9,'effectFireStormDamaged',targetname=m.name)		

	def castSpellIceStorm(self,spell,matchData,currentTurn):

		spell.resolve = 1
		caster=matchData.getParticipantByID(spell.casterID)
		caster.stateIceStormsThisTurn+=1

	def resolveSpellIceStorm(self,spell,matchData,currentTurn):

		caster=matchData.getParticipantByID(spell.casterID)
		#log("An Ice Storm rages through the circle!")
		matchData.addLogEntry(caster.ID,9,'castIceStormResolved')

		for p in matchData.participantList:
			if p.isAlive:
				if p.statuses['ResistCold']>0:
					#log(p.name+" looks comfortable in the cooling Ice Storm.")
					matchData.addLogEntry(caster.ID,9,'effectResistCold',name=p.name)
				else:	
					p.decreaseHP(5)
					#log(p.name+" is frozen by the raging Ice Storm, for 5 damage.")
					matchData.addLogEntry(caster.ID,9,'effectIceStormDamaged',targetname=p.name)		
		for m in matchData.monsterList:
			if m.isAlive:
				if m.statuses['ResistCold']>0:
					#log(m.name+" looks comfortable in the cooling Ice Storm.")
					matchData.addLogEntry(caster.ID,9,'effectResistCold',name=m.name)
				else:	
					m.decreaseHP(5)
					#log(m.name+" is frozen by the raging Ice Storm, for 5 damage.")
					matchData.addLogEntry(caster.ID,9,'effectIceStormDamaged',targetname=m.name)		

def checkSpellTarget(spell,matchData,currentTurn,checkParticipants=1,checkHands=1,checkMonsters=1,checkBlindness=1,checkInvisibility=1,checkMMirror=1):

	caster=matchData.getParticipantByID(spell.casterID)
	target=None
	
	if checkParticipants and (spell.targetID in matchData.getListOfParticipantsIDs()):
		target=matchData.getParticipantByID(spell.targetID)
	elif checkHands and (spell.targetID in matchData.getListOfParticipantsHandsIDs()):
		target=matchData.getMonsterByTurnAndHand(currentTurn,spell.targetID)
		if target: #there is a hand with this ID and it did summon monster this turn
			spell.targetID=target.ID
	elif checkMonsters and (spell.targetID in matchData.getListOfMonstersIDs()):
		target=matchData.getMonsterByID(spell.targetID)
	if (spell.targetID and not target): #if targetID was for some reason not in any range allocated for targets we check
		spell.targetID=0 #this generally should not happen, but we can safely change target to nobody
	
	#TODO check logic against cornercases - is both caster is blind AND target is invis, what is printed? what if MMirror is also present?
	if spell.targetID and caster.ID!=target.ID: #we cast this spell at another participant or a monster
		if checkBlindness and caster.statuses['Blindness']: #caster is Blind
			#log(caster.name+' casts '+spell.name+' at '+target.name+' but misses due to blindness.')
			matchData.addLogEntry(caster.ID,5,'castGeneralMissesBlindness',name=caster.name,spellname=spell.name,targetname=target.name)
			spell.targetID=0 #redirect to nobody
		if checkInvisibility and target.statuses['Invisibility']: #target is Invisible
			#log(caster.name+' casts '+spell.name+' at '+target.name+' but misses due to invisibility.')
			matchData.addLogEntry(caster.ID,5,'castGeneralMissesInvisibility',name=caster.name,spellname=spell.name,targetname=target.name)
			spell.targetID=0 #redirect to nobody
		if checkMMirror and target.statuses['MagicMirror']: #target protected by Magic Mirror
			if target.statuses['Blindness']:
				#log(target.name+' reflects the spell at '+caster.name+', but misses due to Blindness.')
				matchData.addLogEntry(caster.ID,5,'castGeneralReflectMissesBlindness',name=caster.name,spellname=spell.name,targetname=target.name)
				spell.targetID=0
			elif caster.statuses['Invisibility']:
				#log(target.name+' reflects the spell at '+caster.name+', but misses due to invisibility.')
				matchData.addLogEntry(caster.ID,5,'castGeneralReflectMissesInvisibility',name=caster.name,spellname=spell.name,targetname=target.name)
				spell.targetID=0
			elif caster.statuses['MagicMirror']: #caster is also protected by Magic Mirror
				#log(caster.name+' casts '+spell.name+' at '+target.name+'. The spell bounces between Magic Mirrors until it is gone.')
				matchData.addLogEntry(caster.ID,5,'castGeneralDoubleMagicMirror',name=caster.name,spellname=spell.name,targetname=target.name)
				spell.targetID=0
			else:
				#log(caster.name+' casts '+spell.name+' at '+target.name+'. The spell bounces off Magic Mirror back to '+caster.name+'.')
				matchData.addLogEntry(caster.ID,7,'castgeneralMagicMirrorSuccess',name=caster.name,spellname=spell.name,targetname=target.name)
				spell.targetID=caster.ID #spell is mirrored
				target=caster
	#spell.printSpellDataTmp()
					
	if spell.targetID==0: #we cast this spell at nobody
		#log(caster.name+' casts '+spell.name+' at nobody.')
		matchData.addLogEntry(caster.ID,2,'castGeneralNobody',name=caster.name,spellname=spell.name)
	else:
		#log(caster.name+' casts '+spell.name+' at '+target.name+'.')
		matchData.addLogEntry(caster.ID,2,'castGeneral',name=caster.name,spellname=spell.name,targetname=target.name)
		
	return target
