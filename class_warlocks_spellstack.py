from class_warlocks_actor import WarlocksMatchData, WarlocksMonster
from class_spell import SpellStack
import random
from functions_output import *

class WarlocksSpellStack(SpellStack):
	def __init__(self):
		SpellStack.__init__(self)

	def cast(self,matchSpellBook,matchActors,currentTurn):

		for spell in self.stack:
			for d in matchSpellBook.spellDefinitions:
				if spell.ID==d['ID']:
					funcName=getattr(self,'cast'+d['funcName'])
					funcName(spell,matchActors,currentTurn)
					break

	def resolve(self,matchSpellBook,matchActors,currentTurn):

		for spell in self.stack:
			if spell.resolve==1:
				for d in matchSpellBook.spellDefinitions:
					if spell.ID==d['ID']:
						funcName=getattr(self,'resolve'+d['funcName'])
						funcName(spell,matchActors,currentTurn)
						break

	def spellSelectTarget(self,orderTargetID,spellDefaultTarget,participantID,matchActors):
		
		targetID=-1
		if orderTargetID==0:
			targetID=0 # target at nobody
		elif (orderTargetID>0) and (orderTargetID in matchActors.getListOfTargetsIDs()):
			targetID=orderTargetID # target at player with this ID
		elif spellDefaultTarget == 'self':
			targetID=participantID # target at self
		elif spellDefaultTarget == 'opponent':
			targetOptions=matchActors.getListOfOpponentsIDs(participantID) # target at a random target
			targetID=random.choice(targetOptions) # target at a random target
		else: # castSpellLH.defaulTarget == 'nobody':
			targetID=0 # target at nobody
		return targetID

	def selectSpellsForStack(self,playerOrders,matchActors,currentTurn):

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
			castSpellLH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellLH.defaultTarget, playerOrders['participantID'], matchActors)
			castSpellLH.casterID = playerOrders['participantID']
			castSpellLH.castTurn = currentTurn
			caster=matchActors.getParticipantByID(castSpellLH.casterID)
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
			castSpellRH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellRH.defaultTarget, playerOrders['participantID'], matchActors)
			castSpellRH.casterID = playerOrders['participantID']
			castSpellRH.castTurn = currentTurn
			caster=matchActors.getParticipantByID(castSpellRH.casterID)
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
			caster=matchActors.getParticipantByID(castSpellBH.casterID)
			if castSpellBH.usedHand==1:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellBH.defaultTarget, playerOrders['participantID'], matchActors)
				if (castSpellBH.ID in [10,12,26,27,28,29]) and (caster.statuses['Permanency']>0) and ('makeLHSpellPermanent' in playerOrders):
					castSpellBH.duration=9999
					caster.statuses['Permanency']=0
					matchData.addLogEntry(p.ID,7,'effectPermanency',name=caster.name)
					#log(caster.name+' attempts to make the spell permanent!')
			if castSpellBH.usedHand==2:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellBH.defaultTarget, playerOrders['participantID'], matchActors)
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

	def checksBeforeResolution(self,matchSpellBook,matchActors):

		for p in matchActors.participantList: #checking multiple mindspells on participants
			if p.isAlive and p.stateMindSpellsThisTurn>1:
				p.removeMindSpells()
				for s in self.stack:
					#TODO replace [15,16,17,18,19,20] with .getIDsOfMindSpells or something
					if s.targetID==p.ID and s.resolve==1 and s.ID in [15,16,17,18,19,20]:
						s.resolve=0
				matchData.addLogEntry(p.ID,6,'effectMindSpellCancel',targetname=p.name)
				#log(p.name+" shakes his head and regains control, as enchantments cancel each other out.")
		for m in matchActors.monsterList: #checking multiple mindspells on monsters
			if m.isAlive and m.stateMindSpellsThisTurn>1:
				m.removeMindSpells()
				for s in self.stack:
					if s.targetID==m.ID and s.resolve==1 and s.ID in [15,16,17,18,19,20]:
						s.resolve=0
				matchData.addLogEntry(p.ID,6,'effectMindSpellCancel',targetname=m.name)
				#log(m.name+" shakes his head and regains control, as enchantments cancel each other out.")

		fireStormsThisTurn=0
		iceStormsThisTurn=0
		for p in matchActors.participantList:
			if p.isAlive:
				fireStormsThisTurn+=p.stateFireStormsThisTurn
				iceStormsThisTurn+=p.stateIceStormsThisTurn
		fireElementalIDs=matchActors.getListOfMonstersByType(5)
		fireElementalExists=len(fireElementalIDs)
		iceElementalIDs=matchActors.getListOfMonstersByType(6)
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
					matchActors.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectFireStormIceElementalCancel')
				#log("Ice Elemental melts, calming and cooling the Fire Storm.")
			if fireElementalExists:
				for e in fireElementalIDs:
					matchActors.setDestroyBeforeAttackByID(e)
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
					matchActors.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectIceStormFireElementalCancel')
				#log("The Fire Elemental melts the oncoming Ice Storm, and is destroyed by the ensuing water.")
			if iceElementalExists:
				for e in iceElementalIDs:
					matchActors.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID,10,'effectElementalAbsorbedByStorm',name=e.name)
				#log("The Ice Elemental flies away with the storm.")

	#TODO consider how perm mindspell works and how a new cast overwrites cast length
	# also perm para + once para should clear for 1 turn, same for other mindspells
	# maybe that warrants a separate set of statuses?

	def checksAfterResolution(self,matchActors):

		#if both types of elems present, mark them for death before attacks
		fireElementalIDs=matchActors.getListOfMonstersByType(5)
		fireElementalExists=len(fireElementalIDs)
		iceElementalIDs=matchActors.getListOfMonstersByType(6)
		iceElementalExists=len(iceElementalIDs)

		if fireElementalExists and iceElementalExists:
			for e in fireElementalIDs:
				matchActors.setDestroyBeforeAttackByID(e)
			for e in iceElementalIDs:
				matchActors.setDestroyBeforeAttackByID(e)
			matchData.addLogEntry(p.ID,10,'effectFireElementalIceElementalCancel')
			#log("Opposing Elementals destroy each other!")

	def putDelayedSpellOnStack(self,spell):
		#p=matchActors.getParticipantByID(participantID)
		#if p.stateDelayedSpell:
		spellStack.add(spell)

	def castSpellDispelMagic(self,spell,matchActors,currentTurn):
		
		target = checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced
		spell.resolve = 1

	def resolveSpellDispelMagic(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)

		#spellStack.filter([spell.ID]) #remove spells with ID!=1 from stack
		for s in spellStack.stack:
			#TODO replace [1] with .getIDsOfDispelMagicSpell or something
			if s.ID not in [1]:
				s.resolve=0
		
		for p in matchActors.participantList: #remove all effects from all participants
			if p.isAlive:
				p.initStatuses()

		if target: #give Shield to the target
			target.statuses['PShield']=1

		for m in matchActors.monsterList: #destroy all monsters EOT
			if m.isAlive:
				m.setDestroyEOT()

		log('All magical effects are erased! All other spells fail!')
				
	def castSpellCounterSpell(self,spell,matchActors,currentTurn):
		
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if not target: #cast at nobody
			log('A Counter Spell drifts away aimlessly.')
		else: #cast at target
			spell.resolve = 1

	def resolveSpellCounterSpell(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		log(target.name+' is covered by a magical glowing shield.')
		target.statuses['PShield']=1
		target.statuses['MShield']=1

	def castSpellMagicMirror(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if not target:
			log('A Magic Mirror dissipates into the air.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s Magic Mirror is absorbed into a glow.")
		else: #cast at target
			spell.resolve = 1

	def resolveSpellMagicMirror(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		log(target.name+' is covered by a reflective shield.')
		target.statuses['MagicMirror']=1

	def castSpellSummonGoblin(self,spell,matchActors,currentTurn):

		#monsterType=1
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		#TODO here (and for Ogre Trol and Giant) should be check of valid target, if nobody then:
		#log 'CastSummonMonsterNobody'
		if target.statuses['MShield']>0:
			log(caster.name+"'s Goblin is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonGoblin(self,spell,matchActors,currentTurn):

		monsterType=1
		self.resolveSpellSummonMonster(spell,monsterType,matchActors)

	def castSpellSummonOgre(self,spell,matchActors,currentTurn):

		#monsterType=2
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Ogre is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonOgre(self,spell,matchActors,currentTurn):

		monsterType=2
		self.resolveSpellSummonMonster(spell,monsterType,matchActors)

	def castSpellSummonTroll(self,spell,matchActors,currentTurn):
		
		#monsterType=3
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Troll is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonTroll(self,spell,matchActors,currentTurn):

		monsterType=3
		self.resolveSpellSummonMonster(spell,monsterType,matchActors)

	def castSpellSummonGiant(self,spell,matchActors,currentTurn):
		
		#monsterType=4
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

		if target.statuses['MShield']>0:
			log(caster.name+"'s Giant is absorbed into a Counterspell glow.")
		else:
			spell.resolve = 1
		#self.castSpellSummonMonster(spell,monsterType)

	def resolveSpellSummonGiant(self,spell,matchActors,currentTurn):

		monsterType=4
		self.resolveSpellSummonMonster(spell,monsterType,matchActors)

	def castSpellSummonFireElemental(self,spell,matchActors,currentTurn):
		
		spell.resolve=1

	def resolveSpellSummonFireElemental(self,spell,matchActors,currentTurn):

		monsterType=5
		self.resolveSpellSummonMonster(spell,monsterType,matchActors)

	def castSpellSummonIceElemental(self,spell,matchActors,currentTurn):

		spell.resolve=1
		
	def resolveSpellSummonIceElemental(self,spell,matchActors,currentTurn):

		monsterType=6
		self.resolveSpellSummonMonster(spell,monsterType,matchActors)

	def resolveSpellSummonMonster(self,spell,monsterType,matchActors):
		
		#spell.printSpellDataTmp()
		caster=matchActors.getParticipantByID(spell.casterID)
		newMonster=WarlocksMonster(spell.casterID,monsterType,spell.casterID,spell.casterID*10+spell.usedHand,spell.castTurn)

		if monsterType in [1,2,3,4]:
		
			target=matchActors.getActorByID(spell.targetID)

			if target.type==1: #player
				newMonster.controllerID=target.ID
			elif target.type==2: #monster
				newMonster.controllerID=target.controllerID
			monsterID=matchActors.getNextMonsterID()
			newMonster.setIDs(monsterID)

			orderedtargetID=-1
			if orderedtargetID==-1:
				orderedtargetID=random.choice(matchActors.getListOfOpponentsIDs(spell.casterID))
			newMonster.attackID=orderedtargetID

			matchActors.monsterList.append(newMonster)
			#aliveMonstersIDs.append(newMonster.ID)
			log(newMonster.name+' is summoned to serve '+caster.name+'.')
	
		elif monsterType in [5,6]:
		
			target=None
			spell.targetID=0
			newMonster.controllerID=spell.casterID

			fireElementalIDs=matchActors.getMonsterByType(5)
			fireElementalExists=len(fireElementalIDs)
			iceElementalIDs=matchActors.getMonsterByType(6)
			iceElementalExists=len(iceElementalIDs)

			#remove previous elem of the same type right now
			if monsterType==5:
				if fireElementalExists: #there are previous fire elems
					for e in fireElementalIDs:
						matchActors.setDestroyNow(e)
					log('Fire Elementals merge into one.')
			if monsterType==6:
				if iceElementalExists: #there are previous fire elems
					for e in iceElementalIDs:
						matchActors.setDestroyNow(e)
					log('Ice Elementals merge into one.')

			monsterID=matchActors.getNextMonsterID()
			newMonster.setIDs(monsterID)
			matchActors.monsterList.append(newMonster)
			aliveMonstersIDs.append(newMonster.ID)
			if monsterType==5:
				log('A Fire Elemental appears in a furious roar of flame!')
			elif monsterType==6:
				log('An Ice Elemental appears in a sudden rush of arctic wind!')
			
	def castSpellHaste(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+' shield sparkles rapidly for a moment.')
		else:
			spell.resolve = 1

	def resolveSpellHaste(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.statuses['Haste']<9999:
			target.statuses['Haste']=spell.duration
			log(target.name+' speeds up!')

	def castSpellTimeStop(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+' shield looks thicker for a moment, then fades back.')
		else:
			spell.resolve = 1

	def resolveSpellTimeStop(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['TimeStop']=1
		log(target.name+' flickers out of time!')

	def castSpellProtection(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield looks momentarily more solid.")
		else:
			spell.resolve = 1

	def resolveSpellProtection(self,spell,matchActors,currentTurn):
		
		target=matchActors.getActorByID(spell.targetID)
		if target.statuses['PShield']<9999:
			target.statuses['PShield']=spell.duration
			log(target.name+' is surrounded by a thick shimmering shield.')

	def castSpellResistHeat(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield looks thicker for a moment, then fades back.")
		else:
			spell.resolve = 1

	def resolveSpellResistHeat(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==5:
			matchActors.setDestroyBeforeAttackByID(spell.targetID)
			log('Fire Elemental is destroyed by a Resist Heat spell.')
			pass
		else:
			target.statuses['ResistHeat']=spell.duration
			log(target.name+' is covered in a coat of sparkling frost.')

	def castSpellResistCold(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield looks thicker for a moment, then fades back.")
		else:
			spell.resolve = 1

	def resolveSpellResistCold(self,spell,matchActors,currentTurn):
		
		target=matchActors.getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==6:
			matchActors.setDestroyBeforeAttackByID(spell.targetID)
			log('Ice Elemental is destroyed by a Resist Cold spell.')
			pass
		else:
			target.statuses['ResistCold']=spell.duration
			log(target.name+' is covered by a warm glow.')

	def castSpellParalysis(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Paralysis effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellParalysis(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Paralysis']=spell.duration
		target.paralyzedByID=caster.ID
		log(target.name+"'s hands start to stiffen.")

	def castSpellAmnesia(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Amnesia effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellAmnesia(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Amnesia']=spell.duration
		log(target.name+" starts to look blank.")

	def castSpellFear(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Fear effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellFear(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Fear']=spell.duration
		log(target.name+" cringes in fear.")

	def castSpellMaladroitness(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Maladroitness effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellMaladroitness(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Maladroitness']=spell.duration
		log(target.name+" starts to lose coordination.")

	def castSpellCharmMonster(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Charm Monster effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellCharmMonster(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)

		if target.actorType==1: #participant
			log(target.name+" ignores "+caster.name+"'s appeal to his baser instincts.")
		else:
			target.controllerID=caster.ID
			log(target.name+" looks, glassy-eyed, at "+caster.name+".")

	def castSpellCharmPerson(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		elif target.affectedByPermanentMindspell():
			log('The permanent mindspell on '+target.name+' overrides the Charm Person effect.')
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellCharmPerson(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)

		if target.actorType==2: #monster
			log(target.name+" appears unaffected by "+caster.name+"'s intellectual charms.")
		else:
			target.stateMindSpellsThisTurn+=1
			target.statuses['CharmPerson']=1
			target.charmedByID=caster.ID
			target.controllerID=caster.ID
			log(target.name+" looks intrigued by "+caster.name+".")

	def castSpellDisease(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellDisease(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			target.statuses['Disease']=1
			#TODO move log to EOT effects
			log(target.name+' starts coughing up blood.')
		else:
			target.statuses['Disease']=spell.duration
			#TODO move log to EOT effects
			log(target.name+" starts to look sick.")

	def castSpellPoison(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellPoison(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			target.statuses['Poison']=1
			#TODO move log to EOT effects
			log(target.name+' starts coughing up blood.')
		else:
			target.statuses['Poison']=spell.duration
			#TODO move log to EOT effects
			log(target.name+" starts to look sick.")

	def castSpellCureLightWounds(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1

	def resolveSpellCureLightWounds(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.increaseHP(1)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		log(target.name+" is healed.")

	def castSpellCureHeavyWounds(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1

	def resolveSpellCureHeavyWounds(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.increaseHP(2)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		target.statuses['Disease']=0
		log(target.name+" is healed.")

	def castSpellAntiSpell(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield fizzles slightly.")
		else:
			spell.resolve = 1

	def resolveSpellAntiSpell(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['AntiSpell']=1
			log(target.name+"'s half-done spells fizzle and die.")

	def castSpellBlindness(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield disappears for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellBlindness(self,spell,matchActors,currentTurn):

		#TODO invis and blind now turn on immediately, but they should take effect EOT
		#MurOllavan's eyes are covered with scales!
		target=matchActors.getActorByID(spell.targetID)
		if target.type==1 and target.statuses['Blindness']<9999: #participant
			target.statuses['Blindness']=spell.duration
			log("Scales start to grow over "+target.name+"'s eyes!")
		elif target.type==2: #monster
			matchActors.setDestroyBeforeAttackByID(spell.targetID)
			log(target.name+" is hit by a Blindness spell, and is annihilated by the magical overload.")

	def castSpellInvisibility(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield disappears for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellInvisibility(self,spell,matchActors,currentTurn):

		#TODO invis and blind now turn on immediately, but they should take effect EOT
		#There is a flash, and BioLogIn disappears!
		target=matchActors.getActorByID(spell.targetID)
		if target.type==1 and target.statuses['Invisibility']<9999: #participant
			target.statuses['Invisibility']=spell.duration
			log(target.name+" begins to shimmer.")
		elif target.type==2: #monster
			matchActors.setDestroyBeforeAttackByID(spell.targetID)
			log(target.name+" is hit by an Invisibility spell, and is annihilated by the magical overload.")

	def castSpellPermanency(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield intensified momentarily.")
		else:
			spell.resolve = 1

	def resolveSpellPermanency(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1 and target.statuses['Permanency']<9999: #participant
			target.statuses['Permanency']=spell.duration
			log(target.name+" begins glowing faintly.")

	def castSpellDelayEffect(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield intensified momentarily.")
		else:
			spell.resolve = 1

	def resolveSpellDelayEffect(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1 and target.statuses['DelayEffect']<9999: #participant
			target.statuses['DelayEffect']=spell.duration
			log(target.name+" begins glowing faintly.")

	def castSpellRemoveEnchantment(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield flickers, but remains firm.")
		else:
			spell.resolve = 1

	def resolveSpellRemoveEnchantment(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.removeEnchantments()
		if target.type==1: #participant
			log(target.name+"'s surrounding magical energies are grounded.")
		elif target.type==2: #monster
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+" is hit by Remove Enchantment, and starts coming apart at the seams.")

	def castSpellShield(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The shimmer of a shield briefly covers the circle, then dissolves.')
		elif target.statuses['MShield']>0:
			#log('No text')
			pass
		else:
			spell.resolve = 1

	def resolveSpellShield(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['PShield']=1
		log(target.name+" is covered by a shimmering shield.")

	def castSpellMagicMissile(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A magic missile flies off into the distance.')
		elif target.statuses['PShield']>0:
			log("A magic missile bounces off "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellMagicMissile(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(1)
		log(target.name+" is hit by a Magic Missile, for 1 damage.")

	def castSpellCauseLightWounds(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1

	def resolveSpellCauseLightWounds(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(2)
		log("Wounds appear all over "+target.name+"'s body!")

	def castSpellCauseHeavyWounds(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1

	def resolveSpellCauseHeavyWounds(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(3)
		log("Wounds appear all over "+target.name+"'s body!")

	def castSpellFireball(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A fireball flies into the distance and burns itself out.')
		elif target.statuses['MShield']>0:
			log("A fireball strikes, and flames roar all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellFireball(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==6:
			matchActors.setDestroyBeforeAttackByID(spell.targetID)
			log('Ice Elemental is destroyed by a Fireball spell.')
		elif target.statuses['ResistHeat']==0:
			target.decreaseHP(5)
			log("A fireball strikes "+target.name+", burning him for 5 damage.")
		else:
			log("A fireball strikes, and flames roar around "+target.name+". He stands calmly in the inferno.")

	def castSpellLightningBolt(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellLightningBolt(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(5)
		log(target.name+" is hit by a bolt of lightning, for 5 damage.")

	def castSpellClapOfLightning(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellClapOfLightning(self,spell,matchActors,currentTurn):

		caster=getActorByID(spell.casterID)
		if caster.stateCastClapOfLightning==0:
			target=matchActors.getActorByID(spell.targetID)
			target.decreaseHP(5)
			log(target.name+" is hit by a bolt of lightning, for 5 damage.")
			caster.stateCastClapOfLightning+=1
		else:
			log(target.name+" tries to cast Clap of Lightning, but doesn't have the charge for it.")

	def castSpellFingerOfDeath(self,spell,matchActors,currentTurn):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		else:
			spell.resolve = 1

	def resolveSpellFingerOfDeath(self,spell,matchActors,currentTurn):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
		elif target.type==1:
			participantList.setDestroyEOT(spell.targetID)
		log(target.name+" is touched with the Finger of Death.")

	def castSpellFireStorm(self,spell,matchActors,currentTurn):

		spell.resolve = 1
		caster=matchActors.getParticipantByID(spell.casterID)
		caster.stateFireStormsThisTurn+=1

	def resolveSpellFireStorm(self,spell,matchActors,currentTurn):

		log("A Fire Storm rages through the circle!")
		for p in matchActors.participantList:
			if p.isAlive:
				if p.statuses['ResistHeat']>0:
					log(p.name+" basks in the heat of the Fire Storm.")
				else:	
					p.decreaseHP(5)
					log(p.name+" is burnt in the raging Fire Storm, for 5 damage.")
		for m in matchActors.monsterList:
			if m.isAlive:
				if m.statuses['ResistHeat']>0:
					log(m.name+" basks in the heat of the Fire Storm.")
				else:	
					m.decreaseHP(5)
					log(m.name+" is burnt in the raging Fire Storm, for 5 damage.")

	def castSpellIceStorm(self,spell,matchActors,currentTurn):

		spell.resolve = 1
		caster=matchActors.getParticipantByID(spell.casterID)
		caster.stateIceStormsThisTurn+=1

	def resolveSpellIceStorm(self,spell,matchActors,currentTurn):

		log("An Ice Storm rages through the circle!")
		for p in matchActors.participantList:
			if p.isAlive:
				if p.statuses['ResistCold']>0:
					log(p.name+" looks comfortable in the cooling Ice Storm.")
				else:	
					p.decreaseHP(5)
					log(p.name+" is frozen by the raging Ice Storm, for 5 damage.")
		for m in matchActors.monsterList:
			if m.isAlive:
				if m.statuses['ResistCold']>0:
					log(m.name+" looks comfortable in the cooling Ice Storm.")
				else:	
					m.decreaseHP(5)
					log(m.name+" is frozen by the raging Ice Storm, for 5 damage.")

def checkSpellTarget(spell,matchActors,currentTurn,checkParticipants=1,checkHands=1,checkMonsters=1,checkBlindness=1,checkInvisibility=1,checkMMirror=1):

	caster=matchActors.getParticipantByID(spell.casterID)
	target=None
	
	if checkParticipants and (spell.targetID in matchActors.getListOfParticipantsIDs()):
		target=matchActors.getParticipantByID(spell.targetID)
	elif checkHands and (spell.targetID in matchActors.getListOfParticipantsHandsIDs()):
		target=matchActors.getMonsterByTurnAndHand(currentTurn,spell.targetID)
		if target: #there is a hand with this ID and it did summon monster this turn
			spell.targetID=target.ID
	elif checkMonsters and (spell.targetID in matchActors.getListOfMonstersIDs()):
		target=matchActors.getMonsterByID(spell.targetID)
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
	#spell.printSpellDataTmp()
					
	if spell.targetID==0: #we cast this spell at nobody
		log(caster.name+' casts '+spell.name+' at nobody.')
	else:
		log(caster.name+' casts '+spell.name+' at '+target.name+'.')
		
	return target
