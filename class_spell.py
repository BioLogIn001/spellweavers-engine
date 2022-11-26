import re
import random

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

	def spellSelectTarget(self,orderTargetID,spellDefaultTarget,participantID,aliveTargetsIDs):
		
		targetID=-1
		if orderTargetID==0:
			targetID=0 # target at nobody
		elif (orderTargetID>0) and (orderTargetID in aliveTargetsIDs):
			targetID=orderTargetID # target at player with this ID
		elif spellDefaultTarget == 'self':
			targetID=participantID # target at self
		elif spellDefaultTarget == 'opponent':
			targetID=matchParticipants.getAliveOpponentsIDs(participantID) # target at a random target
#			targetID=random.choice(aliveOpponentsMatchIDs) # target at a random target
		else: # castSpellLH.defaulTarget == 'nobody':
			targetID=0 # target at nobody
		return targetID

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