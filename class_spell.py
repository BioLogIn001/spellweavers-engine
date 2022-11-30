import re
#import random
#from functions_output import *

class SpellBook:
	def __init__(self, spellbookTitle, spellbookDictionary):
		self.Title = spellbookTitle
		self.Dictionary = spellbookDictionary
		self.Spells = []
		#self.StateBasedEffects = []

	def addSpell(self,spellDefinition):
		spell=Spell(spellDefinition['ID'],spellDefinition['name'],spellDefinition['patterns'],spellDefinition['defaultTarget'],spellDefinition['duration'],self.Dictionary)
		self.Spells.append(spell)

class Spell:
	def __init__(self, spellID, spellName, spellGestures, spellDefaultTarget, spellDuration, spellbookDictionary):
		self.ID = spellID
		self.name = spellName
		self.defaultTarget = spellDefaultTarget
		self.duration = spellDuration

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
		self.possibleSpellsLH=[]
		self.possibleSpellsRH=[]

	def add(self,spell):
		self.stack.append(spell)

	def sortByID(self):
		self.stack.sort(key=lambda spell: spell.ID)

	def printAllSpellsCastText(self):
		for spell in self.stack:
			spell.printCastText()

	def matchSpellPattern(self, participantID, ordersTurn, spells):
		
		patternLHReversed=ordersTurn[participantID]['gesturesLH'][::-1]
		patternRHReversed=ordersTurn[participantID]['gesturesRH'][::-1]

		for spell in spells: # cycle through spellbook in spellbook
			for pattern in spell.patterns: # some spells can be cast with different patterns
				# check spell pattern for LH cast
				x=re.search('^'+pattern['mainhandReversed']+'.*$',patternLHReversed) # match (reversed) mainhand pattern with LH
				y=re.search('^'+pattern['offhandReversed']+'.*$',patternRHReversed) # match (reversed) offhand pattern with RH
				if x and y: # if (reversed) patterns match for both hands, the spell is available
					spellTmp=spell
					spellTmp.usedPattern=pattern # save pattern used to cast the spell
					spellTmp.casterID=participantID
					self.possibleSpellsLH.append(spellTmp) # add spell+pattern to list of possible LH spells
				# check spell pattern for RH cast
				x=re.search('^'+pattern['mainhandReversed']+'.*$',patternRHReversed) # matching (reversed) mainhand pattern with RH
				y=re.search('^'+pattern['offhandReversed']+'.*$',patternLHReversed) # matching (reversed) offhand pattern with LH
				if x and y: # if (reversed) patterns match for both hands, the spell is available
					spellTmp=spell
					spellTmp.usedPattern=pattern # save pattern used to cast the spell
					spellTmp.casterID=participantID
					self.possibleSpellsRH.append(spellTmp) # add spell+pattern to list of possible LH spells

	def searchSpellSetByID(self,hand,orderedSpellID,casterID):
		selectedSpell=0
		if hand==1:
			for spell in self.possibleSpellsLH: # check spells in the set
				if spell.ID==orderedSpellID and spell.casterID==casterID:
					selectedSpell=spell
					break
		elif hand==2:
			for spell in self.possibleSpellsRH: # check spells in the set
				if spell.ID==orderedSpellID and spell.casterID==casterID:
					selectedSpell=spell
					break			
		return selectedSpell

	def searchSpellSetByLength(self,hand,selectedSpell,handCount,casterID):
		if hand==1:
			for spell in self.possibleSpellsLH: # check spells in the set
				if spell.usedPattern['handsRequired']==handCount and spell.casterID==casterID: # check only patterns for handCount of hands
					if (not selectedSpell) or (selectedSpell.usedPattern['length']<spell.usedPattern['length']): # check which has longer pattern
						selectedSpell=spell # replace current spell
		elif hand==2:
			for spell in self.possibleSpellsRH: # check spells in the set
				if spell.usedPattern['handsRequired']==handCount and spell.casterID==casterID: # check only patterns for handCount of hands
					if (not selectedSpell) or (selectedSpell.usedPattern['length']<spell.usedPattern['length']): # check which has longer pattern
						selectedSpell=spell # replace current spell			
		return selectedSpell
