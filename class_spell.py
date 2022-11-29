import re
import random
from functions_output import *

class SpellBook:
	def __init__(self, spellbookTitle, spellbookDictionary):
		self.Title = spellbookTitle
		self.Dictionary = spellbookDictionary
		self.Spells = []
		self.StateBasedEffects = []

	def addSpell(self,spellDefinition):
		spell=Spell(spellDefinition[0],spellDefinition[1],spellDefinition[2],spellDefinition[3],self.Dictionary)
		self.Spells.append(spell)

	def matchSpellPattern(self, patternLH, patternRH):
		patternLHReversed=patternLH[::-1]
		patternRHReversed=patternRH[::-1]
		possibleSpellsLH=[]
		possibleSpellsRH=[]

		for spell in self.Spells: # cycle through spellbook in spellbook
			for pattern in spell.patterns: # some spells can be cast with different patterns
				# check spell pattern for LH cast
				x=re.search('^'+pattern['mainhandReversed']+'.*$',patternLHReversed) # match (reversed) mainhand pattern with LH
				y=re.search('^'+pattern['offhandReversed']+'.*$',patternRHReversed) # match (reversed) offhand pattern with RH
				if x and y: # if (reversed) patterns match for both hands, the spell is available
					spellTmp=spell
					spellTmp.usedPattern=pattern # save pattern used to cast the spell
					possibleSpellsLH.append(spellTmp) # add spell+pattern to list of possible LH spells
				# check spell pattern for RH cast
				x=re.search('^'+pattern['mainhandReversed']+'.*$',patternRHReversed) # matching (reversed) mainhand pattern with RH
				y=re.search('^'+pattern['offhandReversed']+'.*$',patternLHReversed) # matching (reversed) offhand pattern with LH
				if x and y: # if (reversed) patterns match for both hands, the spell is available
					spellTmp=spell
					spellTmp.usedPattern=pattern # save pattern used to cast the spell
					possibleSpellsRH.append(spellTmp) # add spell+pattern to list of possible LH spells
		return {'possibleSpellsLH': possibleSpellsLH, 'possibleSpellsRH': possibleSpellsRH}

class Spell:
	def __init__(self, spellID, spellName, spellGestures, spellDefaultTarget, spellbookDictionary):
		self.ID = spellID
		self.name = spellName
		self.defaultTarget = spellDefaultTarget

		self.patterns = []
		for spellNotation in spellGestures:
			notation=spellNotation
			notationReversed=spellNotation[::-1]
			offhandPatternReversedTmp=notationReversed.translate(notationReversed.maketrans(spellbookDictionary))
			mainhandReversed=notationReversed.upper()
			offhandReversed=offhandPatternReversedTmp.upper()
			length=len(notation)
			requiresBothHandsTmp=(offhandReversed[0]!='.')+1
			pattern={'notation': notation, 
					'mainhandReversed': mainhandReversed, 
					'offhandReversed': offhandReversed, 
					'length': offhandReversed, 
					'handsRequired': requiresBothHandsTmp}
			self.patterns.append(pattern)

		self.usedPattern = {}
		self.casterID = 0
		self.targetID = 0
		self.usedHand = 0
		self.castTurn = 0
		self.resolve = 0

	def printSpellDataTmp(self):
		print('ID:'+str(self.ID)+' Name:'+self.name+' CasterID:'+str(self.casterID)+' TargetID:'+str(self.targetID)+' UsedHand:'+str(self.usedHand)+' castTurn:'+str(self.castTurn)+' Resolve:'+str(self.resolve))

	def printCastText(self):
		print("Player "+str(self.casterID)+" uses hand "+str(self.usedHand)+" to cast "+self.name+" at target "+str(self.targetID))

class SBE(Spell):
	pass

class SpellStack:
	def __init__(self):
		self.stack=[]

	def add(self,spell):
		self.stack.append(spell)

	def sortByID(self):
		self.stack.sort(key=lambda spell: spell.ID)

	def printAllSpellsCastText(self):
		for spell in self.stack:
			spell.printCastText()

def searchSpellSetByID(spellSet,orderedSpellID):
	selectedSpell=0
	for spell in spellSet: # check spells in the set
		if spell.ID==orderedSpellID:
			selectedSpell=spell
			break
	return selectedSpell

def searchSpellSetByLength(spellSet,selectedSpell,handCount):
	for spell in spellSet: # check spells in the set
		if spell.usedPattern['handsRequired']==handCount: # check only patterns for handCount of hands
			if (not selectedSpell) or (selectedSpell.usedPattern['length']<spell.usedPattern['length']): # check which has longer pattern
				selectedSpell=spell # replace current spell
	return selectedSpell

def checkSpellTarget(spell,matchActors,currentTurn,checkParticipants=1,checkHands=1,checkMonsters=1,checkBlindness=1,checkInvisibility=1,checkMMirror=1):

	caster=matchActors.getParticipantByID(spell.casterID)
	target=None

	#spell.printSpellDataTmp()

	if checkParticipants and spell.targetID in matchActors.getListOfParticipantsIDs():
		target=matchActors.getParticipantByID(spell.targetID)
	elif checkHands and spell.targetID in matchActors.getListOfParticipantsHandsIDs():
		target=matchActors.getMonsterByTurnAndHand(currentTurn,spell.targetID)
		if target: #there is a hand with this ID and it did summon monster this turn
			spell.targetID=target.ID
	elif checkMonsters and spell.targetID in matchActors.getListOfMonstersIDs():
		target=matchActors.getMonsterByID(spell.targetID)

	'''
	if checkParticipants:
		if spell.targetID in matchActors.getListOfParticipantsIDs():  #is there an alive participant with this ID?
			target=matchActors.getParticipantByID(spell.targetID)
		else: #there is no participant with this ID now
			spell.targetID=0 #this generally should not happen, but we can safely change target to nobody

	if checkHands:
		if spell.targetID in matchActors.getListOfParticipantsHandsIDs(): #is there a hand with this ID?
			target=matchActors.getMonsterByTurnAndHand(currentTurn,spell.targetID)
			if target: #there is a hand with this ID and it did summon monster this turn
				spell.targetID=target.ID
			else: #there is a hand with this ID, but it didn't summon monster this turn
				#log(caster.name+' casts '+spell.name+' at monster '+handOwner.name+' summons with '+handName+'.')
				spell.targetID=0
		else: #there is no hand with this ID now
			spell.targetID=0 #this generally should not happen, but we can safely change target to nobody
		
	if checkMonsters:
		if spell.targetID in matchActors.getListOfMonstersIDs(): #spell is meant for a monster
			target=matchActors.getMonsterByID(spell.targetID)
		else: #there is no monster with this ID now
			spell.targetID=0 #this generally should not happen, but we can safely change target to nobody
	'''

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