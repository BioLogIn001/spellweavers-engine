from class_spell import SpellStack, searchSpellSetByLength, searchSpellSetByID
import random
from functions_output import *

class WarlocksSpellStack(SpellStack):
	def __init__(self):
		SpellStack.__init__(self)

	def cast(self,matchSpellBook):

		for spell in self.stack:
			for d in matchSpellBook.spellDefinitions:
				if spell.ID==d[0]:
					funcName=getattr(matchSpellBook,'cast'+d[4])
					funcName(spell)
					break

	def resolve(self,matchSpellBook):

		for spell in self.stack:
			if spell.resolve==1:
				for d in matchSpellBook.spellDefinitions:
					if spell.ID==d[0]:
						funcName=getattr(matchSpellBook,'resolve'+d[4])
						funcName(spell)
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

	def selectSpellsForStack(self,matchedSpells,playerOrders,matchActors,currentTurn):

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
			castSpellLH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellLH.defaultTarget, playerOrders['participantID'], matchActors)
			castSpellLH.casterID = playerOrders['participantID']
			castSpellLH.castTurn = currentTurn
			self.add(castSpellLH)
		if castSpellRH:
			castSpellRH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellRH.defaultTarget, playerOrders['participantID'], matchActors)
			castSpellRH.casterID = playerOrders['participantID']
			castSpellRH.castTurn = currentTurn
			self.add(castSpellRH)
		if castSpellBH:
			if castSpellBH.usedHand==1:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetLH'], castSpellBH.defaultTarget, playerOrders['participantID'], matchActors)
			if castSpellBH.usedHand==2:
				castSpellBH.targetID = self.spellSelectTarget( playerOrders['orderTargetRH'], castSpellBH.defaultTarget, playerOrders['participantID'], matchActors)
			castSpellBH.casterID = playerOrders['participantID']
			castSpellBH.castTurn = currentTurn
			self.add(castSpellBH)

	def checksBeforeResolution(self,matchSpellBook,matchActors):

		for p in matchActors.participantList: #checking multiple mindspells on participants
			if p.isAlive and p.stateMindSpellsThisTurn>1:
				p.removeMindSpells()
				for s in self.stack:
					if s.targetID==p.ID and s.resolve==1 and s.ID in [15,16,17,178,19,20]:
						s.resolve=0
				log(p.name+" shakes his head and regains control, as enchantments cancel each other out.")
		for m in matchActors.monsterList: #checking multiple mindspells on monsters
			if m.isAlive and m.stateMindSpellsThisTurn>1:
				m.removeMindSpells()
				for s in self.stack:
					if s.targetID==m.ID and s.resolve==1 and s.ID in [15,16,17,178,19,20]:
						s.resolve=0
				log(m.name+" shakes his head and regains control, as enchantments cancel each other out.")

		#TODO here we check for elem+storm interactions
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
					if s.resolve==1 and s.ID in [39,40]:
						s.resolve=0
				log("Fire and Ice storms cancel each other out, leaving just a gentle breeze.")
			if iceElementalExists:
				for s in self.stack:
					if s.resolve==1 and s.ID in [39]:
						s.resolve=0
				for e in iceElementalIDs:
					matchActors.monsterList[e].setDestroyBeforeAttack()
				log("Ice Elemental melts, calming and cooling the Fire Storm.")
			if fireElementalExists:
				for e in fireElementalIDs:
					matchActors.monsterList[e].setDestroyBeforeAttack()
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
					matchActors.monsterList[e].setDestroyBeforeAttack()
				log("The Fire Elemental melts the oncoming Ice Storm, and is destroyed by the ensuing water.")
			if iceElementalExists:
				for e in iceElementalIDs:
					matchActors.monsterList[e].setDestroyBeforeAttack()
				log("The Ice Elemental flies away with the storm.")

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
			log("Opposing Elementals destroy each other!")