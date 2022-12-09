from class_warlocks_actor import WarlocksMatchData, WarlocksMonster
from class_spell import SpellBook, SpellStack
import random
from functions_output import *

class WarlocksSpellBook(SpellBook,SpellStack):
	def __init__(self):

		title = "Ravenblack's Warlocks (ParaFC Maladroit)"
		spellDict = {'C': '.', 'D': '.', 'F': '.', 'P': '.', 'S': '.', 'W': '.', 'T': '.'}
		SpellBook.__init__(self, title, spellDict)
		
		self.spellDictParaFC = {'C': 'C', 'D': 'D', 'F': 'C', 'P': 'P', 'S': 'D', 'W': 'P', 'T': 'T'}
		self.spellDictFear = {'C': 'W', 'D': 'W', 'F': 'W', 'P': 'P', 'S': 'W', 'W': 'W', 'T': 'T'}
		self.validGestures = ['C','D','F','P','S','W','>','-']
		self.validSpellIDs = range(1, 40)
		
		#gestures = 'CDFPSW>-'
		#maxSpellLength = 8

		self.spellDefinitions = [
{'ID': 1,'name':"Dispel Magic",'patterns':["cDPW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellDispelMagic'},
{'ID': 2,'name':"Counter Spell",'patterns':["WPP","WWS"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellCounterSpell'},
{'ID': 3,'name':"Magic Mirror",'patterns':["cw"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellMagicMirror'},
{'ID': 4,'name':"Summon Goblin",'patterns':["SFW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellSummonGoblin'},
{'ID': 5,'name':"Summon Ogre",'patterns':["PSFW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellSummonOgre'},
{'ID': 6,'name':"Summon Troll",'patterns':["FPSFW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellSummonTroll'},
{'ID': 7,'name':"Summon Giant",'patterns':["WFPSFW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellSummonGiant'},
{'ID': 8,'name':"Summon Fire Elemental",'patterns':["cWSSW"],'defaultTarget':'nobody','duration':1,'startEffectNextTurn':0,'funcName':'SpellSummonFireElemental'},
{'ID': 9,'name':"Summon Ice Elemental",'patterns':["cSWWS"],'defaultTarget':'nobody','duration':1,'startEffectNextTurn':0,'funcName':'SpellSummonIceElemental'},
{'ID':10,'name':"Haste",'patterns':["PWPWWc"],'defaultTarget':'self','duration':3,'startEffectNextTurn':1,'funcName':'SpellHaste'},
{'ID':11,'name':"Time Stop",'patterns':["SPPc","SPPFD"],'defaultTarget':'self','duration':1,'startEffectNextTurn':1,'funcName':'SpellTimeStop'},
{'ID':12,'name':"Protection",'patterns':["WWP"],'defaultTarget':'self','duration':3,'startEffectNextTurn':0,'funcName':'SpellProtection'},
{'ID':13,'name':"Resist Heat",'patterns':["WWFP"],'defaultTarget':'self','duration':9999,'startEffectNextTurn':0,'funcName':'SpellResistHeat'},
{'ID':14,'name':"Resist Cold",'patterns':["SSFP"],'defaultTarget':'self','duration':9999,'startEffectNextTurn':0,'funcName':'SpellResistCold'},
{'ID':15,'name':"Paralysis",'patterns':["FFF"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':1,'funcName':'SpellParalysis'},
{'ID':16,'name':"Amnesia",'patterns':["DPP"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':1,'funcName':'SpellAmnesia'},
{'ID':17,'name':"Fear",'patterns':["SWD"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':1,'funcName':'SpellFear'},
{'ID':18,'name':"Maladroitness",'patterns':["DSF"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':1,'funcName':'SpellMaladroitness'},
{'ID':19,'name':"Charm Monster",'patterns':["PSDD"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellCharmMonster'},
{'ID':20,'name':"Charm Person",'patterns':["PSDF"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':1,'funcName':'SpellCharmPerson'},
{'ID':21,'name':"Disease",'patterns':["DSFFFc"],'defaultTarget':'opponent','duration':6,'startEffectNextTurn':1,'funcName':'SpellDisease'},
{'ID':22,'name':"Poison",'patterns':["DWWFWD"],'defaultTarget':'opponent','duration':6,'startEffectNextTurn':1,'funcName':'SpellPoison'},
{'ID':23,'name':"Cure Light Wounds",'patterns':["DFW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellCureLightWounds'},
{'ID':24,'name':"Cure Heavy Wounds",'patterns':["DFPW"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellCureHeavyWounds'},
{'ID':25,'name':"Anti-Spell",'patterns':["SPFP"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellAntiSpell'},
{'ID':26,'name':"Blindness",'patterns':["DFWFd","DWFFd"],'defaultTarget':'opponent','duration':3,'startEffectNextTurn':1,'funcName':'SpellBlindness'},
{'ID':27,'name':"Invisibility",'patterns':["PPws"],'defaultTarget':'self','duration':3,'startEffectNextTurn':1,'funcName':'SpellInvisibility'},
{'ID':28,'name':"Permanency",'patterns':["SPFPSDW"],'defaultTarget':'self','duration':3,'startEffectNextTurn':1,'funcName':'SpellPermanency'},
{'ID':29,'name':"Delay Effect",'patterns':["DWSSSP"],'defaultTarget':'self','duration':3,'startEffectNextTurn':1,'funcName':'SpellDelayEffect'},
{'ID':30,'name':"Remove Enchantment",'patterns':["PDWP"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellRemoveEnchantment'},
{'ID':31,'name':"Shield",'patterns':["P"],'defaultTarget':'self','duration':1,'startEffectNextTurn':0,'funcName':'SpellShield'},
{'ID':32,'name':"Magic Missile",'patterns':["SD"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellMagicMissile'},
{'ID':33,'name':"Cause Light Wounds",'patterns':["WFP"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellCauseLightWounds'},
{'ID':34,'name':"Cause Heavy Wounds",'patterns':["WPFD"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellCauseHeavyWounds'},
{'ID':35,'name':"Fireball",'patterns':["FSSDD"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellFireball'},
{'ID':36,'name':"Lightning Bolt",'patterns':["DFFDD"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellLightningBolt'},
{'ID':37,'name':"Clap of Lightning",'patterns':["WDDc"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellClapOfLightning'},
{'ID':38,'name':"Finger of Death",'patterns':["PWPFSSSD"],'defaultTarget':'opponent','duration':1,'startEffectNextTurn':0,'funcName':'SpellFingerOfDeath'},
{'ID':39,'name':"Fire Storm",'patterns':["SWWc"],'defaultTarget':'nobody','duration':1,'startEffectNextTurn':0,'funcName':'SpellFireStorm'},
{'ID':40,'name':"Ice Storm",'patterns':["WSSc"],'defaultTarget':'nobody','duration':1,'startEffectNextTurn':0,'funcName':'SpellIceStorm'}
]

		for spellDefinition in self.spellDefinitions:
			self.addSpell(spellDefinition)

		SpellStack.__init__(self)

	def getListOfIDsOfPermanentableSpells(self):

		# Haste, Protection, Blindness, Invisibility, Permanency, Delay Effect
		return [10,12,26,27,28,29]

	def getListOfIDsOfMindSpells(self):

		# Paralysis, Amnesia, Fear, Maladroitness, Charm Monster, Charm Person
		return [15,16,17,18,19,20]

	def getListOfIDsOfStormSpells(self):

		# Fire Storm, Ice Storm
		return [39, 40]

	def getListOfIDsOfDispelMagicSpells(self):

		# Dispel Magic
		return [1]

	def getListOfIDsOfFireStormSpells(self):

		# Fire Storm
		return [39]

	def getListOfIDsOfIceStormSpells(self):

		# Ice Storm
		return [40]

	def effectParalysis(self, gesture):
		''' Filter gestures according to ParaFC rules

		Arguments:
		gesture -- str[1], gesture to be filtered

		Returns:
		newGesture -- str[1], filtered gesture
		'''

		newGesture = gesture.translate(gesture.maketrans(self.spellDictParaFC))
		return newGesture

	def effectFear(self, gesture):
		''' Filter gestures according to Fear rules

		Arguments:
		gesture -- str[1], gesture to be filtered

		Returns:
		newGesture -- str[1], filtered gesture
		'''

		newGesture = gesture.translate(gesture.maketrans(self.spellDictFear))
		return newGesture

	def determineGestures(self, matchOrders, matchData):
		''' Determine participants gesture for the turn based on the orders and
		effects they are affected with.

		Arguments:
		ordersTurn -- Orders object, match orders
		matchData -- WarlocksMatchData object, match data
		'''

		for participantID in matchData.getListOfParticipantsIDs():
			# For each participant consider their orders
			p = matchData.getParticipantByID(participantID)
			order = matchOrders.searchOrders(matchData.matchID, 
									matchData.currentTurn, participantID)
			gestureLH = order.gestureLH
			gestureRH = order.gestureRH
			if p.affectedByParalysis():
				# If participant is affected by Para, alter gestures in 
				# paralysed hand using spellbook rules
				orderOppo = matchOrders.searchOrders(matchData.matchID, 
									matchData.currentTurn, p.paralyzedByID)
				paralyzeHandID = orderOppo.paralyzeHandID
				if paralyzeHandID == p.getLHID():
					prevGesture = matchData.getLastGestureLH(participantID)
					gestureLH = self.effectParalysis(prevGesture)
					handname = matchData.getTextStingsByCode('nameLeftHand')
					#matchData.addLogEntry(p.ID, 8, 'effectParalysis1', 
					#						targetname = p.name, handname = handname)
				elif paralyzeHandID == p.getRHID():
					prevGesture = matchData.getLastGestureRH(participantID)
					gestureRH = self.effectParalysis(prevGesture)
					handname = matchData.getTextStingsByCode('nameRightHand')
				matchData.addLogEntry(p.ID, 8, 'effectParalysis1', 
											targetname = p.name, handname = handname)
			if p.affectedByAmnesia():
				# If participant is affected by Amnesia, for both hands 
				# use their previous gestures
				gestureLH = matchData.getLastGestureLH(participantID)
				gestureRH = matchData.getLastGestureRH(participantID)
				matchData.addLogEntry(p.ID, 8, 'effectAmnesia1', 
											targetname = p.name)
			if p.affectedByFear():
				# If participant is affected by Fear, alter gestures in 
				# paralysed hand using spellbook rules
				gestureLH = self.effectFear(gestureLH)
				gestureRH = self.effectFear(gestureRH)
				matchData.addLogEntry(p.ID, 8, 'effectFear1', 
											targetname = p.name)
			if p.affectedByMaladroitness():
				# If participant is affected by Maladroitness, use RH gesture
				# for both hands
				gestureLH = gestureRH
				matchData.addLogEntry(p.ID, 8, 'effectMaladroitness1', 
											targetname = p.name)
			if p.affectedByCharmPerson():
				# If participant is affected by Charm Person, use gesture
				# selected by charmer for selected hand
				handname = ''
				if ordersTurn[p.charmedByID]['charmOrders'][p.LHID]:
					gestureLH = ordersTurn[p.charmedByID]['charmOrders'][p.LHID]
					handname = matchData.getTextStingsByCode('nameLeftHand')
					#matchData.addLogEntry(p.ID, 8, 'effectCharmPerson1', 
					#						name = p.name, handname = handname)
				elif ordersTurn[p.charmedByID]['charmOrders'][p.RHID]:
					gestureRH = ordersTurn[p.charmedByID]['charmOrders'][p.RHID]
					handname = matchData.getTextStingsByCode('nameRightHand')
				matchData.addLogEntry(p.ID, 8, 'effectCharmPerson1', 
											targetname = p.name, handname = handname)
			# Save updated gestures
			matchData.addMatchGesturesTmp(participantID, gestureLH, gestureRH)
			# Output text string(s) for updated gestures
			gestureTexts = matchData.getGestureLogEntry(gestureLH, gestureRH)
			handname = matchData.getTextStingsByCode('nameLeftHand')
			matchData.addLogEntry(p.ID, 1, gestureTexts[0], 
											name = p.name, handname = handname)
			if gestureTexts[1]:
				handname = matchData.getTextStingsByCode('nameRightHand')
				matchData.addLogEntry(p.ID, 1, gestureTexts[1], 
											name = p.name, handname = handname)

	def castSpells(self, matchData):
		''' Cast spells waiting in the queue, calling spell-specific function
		For example, for Dispel Magic spell we use SpellDispelMagic parameter
		from Definitions to call self.castSpellDispelMagic()

		Arguments:
		matchData -- WarlocksMatchData object, match data
		'''

		for spell in self.stack:
			for d in self.spellDefinitions:
				if spell.ID == d['ID']:
					funcName = getattr(self, 'cast' + d['funcName'])
					funcName(spell, matchData)
					break

	def resolveSpells(self, matchData):
		''' Resolve spells waiting in the queue, calling spell-specific function
		For example, for Dispel Magic spell we use SpellDispelMagic parameter
		from Definitions to call self.resolveSpellDispelMagic()
		We resolve onle spells with spell.resolve == 1, which allows to omit 
		some of the previously cast spells that were countered, clashed, etc.

		Arguments:
		matchData -- WarlocksMatchData object, match data
		'''

		for spell in self.stack:
			if spell.resolve == 1:
				for d in self.spellDefinitions:
					if spell.ID == d['ID']:
						funcName = getattr(self, 'resolve' + d['funcName'])
						funcName(spell, matchData)
						break

	def selectSpellTarget(self, orderTargetID, spellDefaultTarget, 
							participantID, matchData):
		''' Select target for the spell based on participant's orders and the 
		default target for this particular spell. 

		Arguments:
		orderTargetID -- int, targetID submitted by the participant
		spellDefaultTarget -- str, default target type of the spell (self, opponent, nobody)
		participantID -- int, ID of caster
		matchData -- WarlocksMatchData object, match data

		Returns:
		targetID -- int, selected spell target
		'''

		targetID = -1
		if orderTargetID == 0:
			# Target nobody
			targetID = 0
		elif (orderTargetID > 0) and (orderTargetID in matchData.getListOfTargetsIDs()):
			# target existing actor or hand
			targetID = orderTargetID
		elif spellDefaultTarget == 'self':
			# target caster
			targetID = participantID
		elif spellDefaultTarget == 'opponent':
			# target random opponent
			targetOptions = matchData.getListOfOpponentsIDs(participantID)
			targetID = random.choice(targetOptions)
		else: # castSpellLH.defaulTarget == 'nobody':
			# Target nobody
			targetID = 0
		return targetID


	#TODO currently we use 'castGeneralNobody' text to print when spell cast at hand with no new summon
	#Ravenblack uses string "{name} casts {spellname} at the monster {targetname} is summoning with his {handname}."
	#The same is true for casts at newly summoned monsters - we do retarget and use 'castGeneral'
	#maybe it is okay. maybe the logic of checkSpellTarget() should be adjusted, in this case we need to check
	#how current implementation resolved situation when something is cast by a blind caster at new summon
	'''
	BioLogIn casts Magic Missile at the monster localGhost is summoning with his right hand.
	Nasty Goblin is summoned to serve localGhost.
	BioLogIn looks intrigued by localGhost.
	Nasty Goblin is hit by a Magic Missile, for 1 damage.

	BioLogIn casts Charm Monster at the monster Alaric is summoning with his left hand.
	BioLogIn casts Shield at himself.
	Alaric wiggles the fingers of his left hand.
	Alaric wiggles the fingers of his right hand.
	Alaric casts Charm Person at himself.
	The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.
	'''

	def checkSpellTarget(self, spell, matchData, 
							checkParticipants = 1, checkHands = 1, checkMonsters = 1, 
							checkBlindness = 1, checkInvisibility = 1, checkMMirror = 1):
		''' Check if spell target
		- is a valid actor
		- is visible
		- is not covered with MMirror.

		Arguments:
		spell -- object of Spell class, the spell that is being cast
		matchData -- object of WarlocksMatchData class, match data
		checkParticipants -- flag to check participants as targets
		checkHands -- flag to check this turn summons as targets
		checkMonsters -- flag to check monsters as targets
		checkBlindness -- flag to check Blindness visibility
		checkInvisibility -- flag to check Invisibility visibility
		checkMMirror --flag to check Magic Mirror bounces

		Returns:
		target -- object of WarlocksParticipant or WarlocksMonster class, or None
		'''

		caster = matchData.getParticipantByID(spell.casterID)
		target = None
		
		# Try to locate submmitted target ID in valid lists according to flags
		if checkParticipants and (spell.targetID in matchData.getListOfParticipantsIDs()):
			target = matchData.getParticipantByID(spell.targetID)
		elif checkHands and (spell.targetID in matchData.getListOfParticipantsHandsIDs()):
			target = matchData.getMonsterByTurnAndHand(matchData.currentTurn,spell.targetID)
			if target: #there is a hand with this ID and it did summon monster this turn
				spell.targetID = target.ID
		elif checkMonsters and (spell.targetID in matchData.getListOfMonstersIDs()):
			target = matchData.getMonsterByID(spell.targetID)
		# If submitted targetID does not match any target, 
		# which should not generally happpen (famous last words),
		# we can safely change target to nobody.
		if (spell.targetID and target is None):
			spell.targetID = 0
		
		# If the spell is cast at another actor, we need to do visibility checks
		if spell.targetID and (caster.ID != target.ID):
			if checkBlindness and caster.affectedByBlindness():
				matchData.addLogEntry(caster.ID, 5, 'castGeneralMissesBlindness', 
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
				spell.targetID = 0 #redirect to nobody
			elif checkInvisibility and target.affectedByInvisibility():
				matchData.addLogEntry(caster.ID, 5, 'castGeneralMissesInvisibility',
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
				spell.targetID = 0 #redirect to nobody
			elif checkMMirror and target.affectedByMMirror():
				# If the target was protected by MMirror, the spell 
				# tries to bounce. In this case we have to check the same 
				# checks again, but with caster and target reversed.
				if target.affectedByBlindness():
					matchData.addLogEntry(caster.ID, 5, 'castGeneralReflectMissesBlindness',
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
					spell.targetID = 0
				elif caster.affectedByInvisibility():
					matchData.addLogEntry(caster.ID, 5, 'castGeneralReflectMissesInvisibility',
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
					spell.targetID = 0
				# If both caster and target are protected by MMirror we consider
				# spell to be fizzled to avoid the infinite loop.
				elif caster.affectedByMMirror():
					matchData.addLogEntry(caster.ID, 5, 'castGeneralDoubleMagicMirror',
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
					spell.targetID = 0
				else:
					matchData.addLogEntry(caster.ID, 7, 'castGeneralMagicMirrorSuccess',
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
					spell.targetID = caster.ID
					target = caster
						
		if spell.targetID == 0:
			matchData.addLogEntry(caster.ID, 2, 'castGeneralNobody', 
								name = caster.name, spellname = spell.name)
		else:
			matchData.addLogEntry(caster.ID, 2, 'castGeneral', 
								name = caster.name, 
								spellname = spell.name, 
								targetname = target.name)
		return target

	def selectSpellsForStack(self, matchOrders, matchData):
		''' Select spells to be cast this turn by this participant 
		from those they theoretically could cast based on their spellflow. 

		Arguments:
		matchOrders -- Orders object, orders for the match
		matchData -- WarlocksMatchData object, match data
		'''
		for participantID in matchData.getListOfParticipantsIDs():
		
			playerOrders = matchOrders.searchOrders(matchData.matchID, 
									matchData.currentTurn, participantID)

			castSpellLH=None
			castSpellRH=None
			castSpellBH=None
			# If participant ordered to cast a spell with a specific ID
			# search for it in the heap for each hand
			if playerOrders.orderSpellLH > 0:
				castSpellLH = self.searchSpellSetByID(1, 
								playerOrders.orderSpellLH, 
								playerOrders.participantID)
			if playerOrders.orderSpellRH > 0:
				castSpellRH = self.searchSpellSetByID(2, 
								playerOrders.orderSpellRH, 
								playerOrders.participantID)

			# If no valid orders were given, start selecting the spell from heap(s)
			# based on the following criteria:
			# - number of hands required (2-handed get priority over 1-handed)
			# - length of spell pattern (longer gets priority)
			# This way WPP is cast over P, PWPWWc over SWWc, and DWWFWD over DFWFd.
			if (castSpellLH is None) and (castSpellRH is None): # check if we can cast a spell from both hands
				castSpellBH = self.searchSpellSetByLength(1, castSpellBH, 
								2, playerOrders.participantID)
				castSpellBH = self.searchSpellSetByLength(2, castSpellBH, 
								2, playerOrders.participantID)
			if (castSpellBH is None) and (castSpellLH is None): # we cannot cast anything from BH and nothing pre-selected for LH
				castSpellLH = self.searchSpellSetByLength(1, castSpellLH, 
								1, playerOrders.participantID)
			if (castSpellBH is None) and (castSpellRH is None):  # we cannot cast anything from BH and nothing pre-selected for RH
				castSpellRH = self.searchSpellSetByLength(2, castSpellRH, 
								1, playerOrders.participantID)

			if castSpellLH:
				# If the spell was selected, choose it's target.
				castSpellLH.targetID = self.selectSpellTarget(playerOrders.orderTargetLH, 
										castSpellLH.defaultTarget, 
										playerOrders.participantID, 
										matchData)
				castSpellLH.casterID = playerOrders.participantID
				castSpellLH.castTurn = matchData.currentTurn
				caster = matchData.getParticipantByID(castSpellLH.casterID)
				# Check if it should be made permanent
				if ((castSpellLH.ID in self.getListOfIDsOfPermanentableSpells()) 
						and (caster.affectedByPermanency()) 
						and ('makeLHSpellPermanent' in playerOrders)):
					castSpellLH.duration = 9999
					caster.statuses['Permanency'] = 0
					matchData.addLogEntry(p.ID, 7, 'effectPermanency', 
											name = caster.name)
				# Check if it should be made delayed
				if ((caster.affectedByDelayEffect()) 
						and ('storeLHSpell' in playerOrders)):
					caster.stateDelayedSpell = castSpellLH
					caster.statuses['DelayEffect'] = 0
					matchData.addLogEntry(p.ID, 7, 'effectDelaySpell', 
											name = caster.name)
				# Else add if to stack
				else:
					self.addSpellToStack(castSpellLH)

			# Repeat the same process for spell(s) selected from other hands.
			if castSpellRH:
				castSpellRH.targetID = self.selectSpellTarget(playerOrders.orderTargetRH, 
											castSpellRH.defaultTarget, 
											playerOrders.participantID, 
											matchData)
				castSpellRH.casterID = playerOrders.participantID
				castSpellRH.castTurn = matchData.currentTurn
				caster=matchData.getParticipantByID(castSpellRH.casterID)
				if ((castSpellRH.ID in self.getListOfIDsOfPermanentableSpells()) 
						and (caster.affectedByPermanency()) 
						and ('makeRHSpellPermanent' in playerOrders)):
					castSpellRH.duration = 9999
					caster.statuses['Permanency'] = 0
					matchData.addLogEntry(p.ID, 7, 'effectPermanency', 
											name = caster.name)
				if ((caster.affectedByDelayEffect()) 
						and ('storeRHSpell' in playerOrders)):
					caster.stateDelayedSpell = castSpellRH
					caster.statuses['DelayEffect'] = 0
					matchData.addLogEntry(p.ID, 7, 'effectDelaySpell', 
											name = caster.name)
				else:
					self.addSpellToStack(castSpellRH)

			# Repeat the same process for spell(s) selected from other hands.
			if castSpellBH:
				caster = matchData.getParticipantByID(castSpellBH.casterID)
				if castSpellBH.usedHand == 1:
					castSpellBH.targetID = self.selectSpellTarget(playerOrders.orderTargetLH, 
											castSpellBH.defaultTarget, 
											playerOrders.participantID, 
											matchData)
					if ((castSpellBH.ID in self.getListOfIDsOfPermanentableSpells()) 
							and (caster.affectedByPermanency()) 
							and ('makeLHSpellPermanent' in playerOrders)):
						castSpellBH.duration = 9999
						caster.statuses['Permanency'] = 0
						matchData.addLogEntry(p.ID, 7, 'effectPermanency', 
											name = caster.name)
				if castSpellBH.usedHand == 2:
					castSpellBH.targetID = self.selectSpellTarget(playerOrders.orderTargetRH, 
											castSpellBH.defaultTarget, 
											playerOrders.participantID, 
											matchData)
					if ((castSpellBH.ID in self.getListOfIDsOfPermanentableSpells()) 
							and (caster.affectedByPermanency()) 
							and ('makeRHSpellPermanent' in playerOrders)):
						castSpellBH.duration = 9999
						caster.statuses['Permanency'] = 0
						matchData.addLogEntry(p.ID, 7, 'effectPermanency', 
											name = caster.name)
				castSpellBH.casterID = playerOrders.participantID
				castSpellBH.castTurn = matchData.currentTurn
				if ((caster.affectedByDelayEffect()) 
							and (castSpellBH.usedHand==1) 
							and ('storeLHSpell' in playerOrders)):
					caster.stateDelayedSpell = castSpellBH
					caster.statuses['DelayEffect'] = 0
					matchData.addLogEntry(p.ID, 7, 'effectDelaySpell', 
											name = caster.name)
				elif ((caster.affectedByDelayEffect()) 
							and (castSpellBH.usedHand==2) 
							and ('storeRHSpell' in playerOrders)):
					caster.stateDelayedSpell = castSpellBH
					caster.statuses['DelayEffect'] = 0
					matchData.addLogEntry(p.ID, 7, 'effectDelaySpell', 
											name = caster.name)
				else:
					self.addSpellToStack(castSpellBH)

	def checkDelayedSpellCast(self, matchOrders, matchData):
		''' Put delayed spell in queue if participant had a banked spell 
		and gave respective orders. 

		Arguments:
		matchOrders -- Orders object, orders for the match
		matchData -- WarlocksMatchData object, match data
		'''

		for participantID in matchData.getListOfParticipantsIDs():

			playerOrders = matchOrders.searchOrders(matchData.matchID, 
									matchData.currentTurn, participantID)

			if playerOrders.castDelayedSpell == 1:
				caster = matchData.getParticipantByID(participantID)
				if caster.stateDelayedSpell is not None:
					target = self.getActorByID(spell.targetID)
					if target is not None:
						targetname = target.name
					else:
						targetname = 'nobody'
						spell.targetID = 0
					self.addSpellToStack(caster.stateDelayedSpell)
					self.addLogEntry(caster.ID, 6, 'effectDelaySpell2', 
										name = caster.name, 
										spellname = caster.stateDelayedSpell.name, 
										targetname = targetname)
					caster.stateDelayedSpell = None

	def checkMindSpellsClash(self, matchData):
		''' Mind spells (that alter gestures for the next turn) clash 
		and fizzle (i.e. negate each other) if cast at the same target. 
		When we attempt to cast a mind spell (for example with .castSpellFear())
		we increase .stateMindSpellsThisTurn counter for the mind spell target.
		Before resolving those spells (calling .resolveSpellFear()) we check
		for clashes here.

		Arguments:
		matchData -- WarlocksMatchData object, match data
		'''

		for p in matchData.participantList:
			if p.isAlive and p.stateMindSpellsThisTurn > 1:
				p.removeMindSpellEffects()
				for s in self.stack:
					if ((s.targetID == p.ID) and (s.resolve == 1) 
							and (s.ID in self.getListOfIDsOfMindSpells())):
						s.resolve=0
				matchData.addLogEntry(p.ID, 6, 'effectMindSpellCancel', 
										targetname = p.name)
		for m in matchData.monsterList:
			if m.isAlive and m.stateMindSpellsThisTurn > 1:
				m.removeMindSpellEffects()
				for s in self.stack:
					if ((s.targetID == m.ID) and (s.resolve == 1) 
							and (s.ID in self.getListOfIDsOfMindSpells())):
						s.resolve = 0
				matchData.addLogEntry(p.ID, 6, 'effectMindSpellCancel', 
										targetname = m.name)

	def checkElementalSpellsClash(self, matchData):
		''' Elemental spells (storms and elementals) clash 
		and fizzle (i.e. negate each other) if cast / present at the turn. 
		When we attempt to cast an elemental spell, we increase 
		.stateFireStormsThisTurn counter for the caster. Here we tally all these
		counters and check here for clashes before resolving those spells.

		Arguments:
		matchData -- WarlocksMatchData object, match data
		'''

		fireStormsThisTurn = 0
		iceStormsThisTurn = 0
		for p in matchData.participantList:
			if p.isAlive:
				fireStormsThisTurn += p.stateFireStormsThisTurn
				iceStormsThisTurn += p.stateIceStormsThisTurn
		fireElementalIDs = matchData.getListOfMonstersByType(5)
		fireElementalExists = len(fireElementalIDs)
		iceElementalIDs = matchData.getListOfMonstersByType(6)
		iceElementalExists = len(iceElementalIDs)

		if fireStormsThisTurn and iceStormsThisTurn:
			# If both Firestorm(s) and Icestorm(s) were cast, fizzle storms
			for s in self.stack:
				if s.resolve == 1 and s.ID in self.getListOfIDsOfStormSpells():
					s.resolve = 0
			matchData.addLogEntry(p.ID, 10, 'effectFireStormIceStormCancel')
	
		if fireElementalExists:
			if fireStormsThisTurn:
				# If Firestorm(s) were cast and Ice Elemental present, absorb elem
				for e in fireElementalIDs:
					matchData.setDestroyNowByID(e)
				elemname = matchData.matchMonsterNames[6][0]
				matchData.addLogEntry(p.ID, 10, 'effectElementalAbsorbedByStorm', 
										name = elemname)
			elif iceStormsThisTurn:
				# If Icestorm(s) were cast and Fire Elemental present, fizzle storms and destroy elem
				for s in self.stack:
					if s.resolve == 1 and s.ID in self.getListOfIDsOfIceStormSpells():
						s.resolve = 0
				for e in fireElementalIDs:
					matchData.setDestroyNowByID(e)
				matchData.addLogEntry(p.ID, 10, 'effectIceStormFireElementalCancel')

		if iceElementalExists:
			if iceStormsThisTurn:
				# If Icestorm(s) were cast and Ice Elemental present, absorb elem
				for e in iceElementalIDs:
					matchData.setDestroyNowByID(e)
				elemname = matchData.matchMonsterNames[6][0]
				matchData.addLogEntry(p.ID, 10, 'effectElementalAbsorbedByStorm', 
										name = elemname)
			elif fireStormsThisTurn:
				# If Firestorm(s) were cast and Ice Elemental present, fizzle storms and destroy elem
				for s in self.stack:
					if s.resolve == 1 and s.ID in self.getListOfIDsOfFireStormSpells():
						s.resolve = 0
				for e in iceElementalIDs:
					matchData.setDestroyNowByID(e)
				matchData.addLogEntry(p.ID, 10, 'effectFireStormIceElementalCancel')

	def castSpellDispelMagic(self, spell, matchData):
		
		# Not checking hands as targets - Dispel Magic prevents summons
		# Not checking Magic Mirror - Dispel Magic prevents mirrors
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 0)
		spell.resolve = 1

	def resolveSpellDispelMagic(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)

		# Remove all non-DispelMagic spells from queue
		for s in self.stack:
			if s.ID not in self.getListOfIDsOfDispelMagicSpells():
				s.resolve = 0
		
		# Remove all effects from all participants
		for p in matchData.participantList:
			if p.isAlive:
				p.initStatuses()

		# Shield target
		if target is not None:
			target.statuses['PShield'] = 1

		# Destroy all monsters EOT
		for m in matchData.monsterList:
			if m.isAlive:
				m.setDestroyEOT()

		p = matchData.getParticipantByID(spell.casterID)
		matchData.addLogEntry(p.ID, 7, 'castDispelMagicResolved')
		if target is not None:
			matchData.addLogEntry(p.ID, 7, 'castShieldResolved', 
									targetname = target.name)
				
	def castSpellCounterSpell(self, spell, matchData):
		
		# Not checking hands - Counterspell resolves before summons
		# Not checking mirror - Counterspell resolves before MMirror
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 0)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castCounterSpellNobody')
		else:
			spell.resolve = 1

	def resolveSpellCounterSpell(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)
		matchData.addLogEntry(p.ID, 7, 'castCounterSpellResolved', 
								targetname = target.name)
		if target.statuses['PShield'] == 0:
			target.statuses['PShield'] = 1
		target.statuses['MShield'] = 1

	def castSpellMagicMirror(self, spell, matchData):

		# Not checking hands - MMirror resolves before summons
		# Not checking mirror - it would produce logical loop otherwise
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 0)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castMagicMirrorNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castMagicMirrorCountered', 
								name = p.name)
		else: #cast at target
			spell.resolve = 1

	def resolveSpellMagicMirror(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)
		matchData.addLogEntry(p.ID, 7, 'castMagicMirrorResolved',
								targetname = target.name)
		target.statuses['MagicMirror'] = 1

	def castSpellSummonGoblin(self, spell, matchData):

		# Not checking hands - summons can't  target fresh summons
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'сastSummonMonsterNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castSummonMonsterCountered', 
								name = p.name, targetname = spell.name)
		else:
			spell.resolve = 1

	def resolveSpellSummonGoblin(self, spell, matchData):

		monsterType = 1
		self.resolveSpellSummonMonster(spell, monsterType, matchData)

	def castSpellSummonOgre(self, spell, matchData):

		# Not checking hands - summons can't  target fresh summons
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'сastSummonMonsterNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castSummonMonsterCountered', name = p.name, targetname = spell.name)
		else:
			spell.resolve = 1

	def resolveSpellSummonOgre(self, spell, matchData):

		monsterType = 2
		self.resolveSpellSummonMonster(spell, monsterType, matchData)

	def castSpellSummonTroll(self, spell, matchData):
		
		# Not checking hands - summons can't  target fresh summons
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'сastSummonMonsterNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castSummonMonsterCountered', name = p.name, targetname = spell.name)
		else:
			spell.resolve = 1

	def resolveSpellSummonTroll(self, spell, matchData):

		monsterType = 3
		self.resolveSpellSummonMonster(spell, monsterType, matchData)

	def castSpellSummonGiant(self, spell, matchData):
		
		# Not checking hands - summons can't  target fresh summons
		target = self.checkSpellTarget(spell, matchData, 1, 0, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'сastSummonMonsterNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castSummonMonsterCountered', name = p.name, targetname = spell.name)
		else:
			spell.resolve = 1

	def resolveSpellSummonGiant(self, spell, matchData):

		monsterType = 4
		self.resolveSpellSummonMonster(spell, monsterType, matchData)

	def castSpellSummonFireElemental(self, spell, matchData):
		
		spell.resolve = 1

	def resolveSpellSummonFireElemental(self, spell, matchData):

		monsterType = 5
		self.resolveSpellSummonMonster(spell, monsterType, matchData)

	def castSpellSummonIceElemental(self, spell, matchData):

		spell.resolve = 1
		
	def resolveSpellSummonIceElemental(self, spell, matchData):

		monsterType = 6
		self.resolveSpellSummonMonster(spell, monsterType, matchData)

	def resolveSpellSummonMonster(self, spell, monsterType, matchData):
		
		newMonster = WarlocksMonster(spell.casterID, monsterType, 
										spell.casterID, 
										spell.casterID * 10 + spell.usedHand, 
										spell.castTurn)
		p = matchData.getParticipantByID(spell.casterID)

		if monsterType in [1,2,3,4]:
			target = matchData.getActorByID(spell.targetID)
			if target.type == 1: #player
				newMonster.controllerID = target.ID
			elif target.type == 2: #monster
				newMonster.controllerID = target.controllerID
			controller = matchData.getParticipantByID(newMonster.controllerID)
			monsterID = matchData.getNextMonsterID()
			newMonster.setIDs(monsterID)
			orderedtargetID = -1
			#if orderedtargetID == -1:
			orderedtargetID = random.choice(matchData.getListOfOpponentsIDs(controller.ID))
			newMonster.attackID = orderedtargetID
			name = matchData.getNewMonsterName(monsterType)
			newMonster.setName(name)

			matchData.monsterList.append(newMonster)
			matchData.addLogEntry(p.ID, 3, 'castSummonMonsterResolved', 
								name = controller.name, targetname=newMonster.name)
	
		elif monsterType in [5,6]:
		
			target = None
			if spell.targetID > 0:
				target = matchData.getParticipantByID(spell.targetID)
			if target is not None:
				targetname = target.name
			else:
				targetname = matchData.getTextStingsByCode('nameNobody')
			spell.targetID = 0
			newMonster.controllerID = spell.casterID
			fireElementalIDs = matchData.getListOfMonstersByType(5)
			fireElementalExists = len(fireElementalIDs)
			iceElementalIDs = matchData.getListOfMonstersByType(6)
			iceElementalExists = len(iceElementalIDs)
			#remove previous elem of the same type right now
			if monsterType == 5 and fireElementalExists: #there are previous fire elems
				for e in fireElementalIDs:
					elem = matchData.getMonsterByID(e)
					elem.setDestroyNow()
			if monsterType == 6 and iceElementalExists: #there are previous ice elems
				for e in iceElementalIDs:
					elem = matchData.getMonsterByID(e)
					elem.setDestroyNow()

			monsterID = matchData.getNextMonsterID()
			newMonster.setIDs(monsterID)
			name = matchData.getNewMonsterName(monsterType)
			newMonster.setName(name)
			matchData.monsterList.append(newMonster)
			#aliveMonstersIDs.append(newMonster.ID)
			if monsterType == 5:
				matchData.addLogEntry(p.ID, 4, 'castFireElementalResolved', 
										name = p.name, targetname = targetname)
				matchData.addLogEntry(p.ID, 4, 'castFireElementalResolved2')
				if fireElementalExists: #there are previous fire elems
					matchData.addLogEntry(p.ID, 6, 'effectFireElementalsMerge')
			elif monsterType == 6:
				matchData.addLogEntry(p.ID, 4,'castIceElementalResolved', 
										name = p.name, targetname = targetname)
				matchData.addLogEntry(p.ID, 4,'castIceElementalResolved2')
				if iceElementalExists: #there are previous ice elems
					matchData.addLogEntry(p.ID, 6, 'effectIceElementalsMerge')

			#if both types of elems present, mark them for death before attacks
			fireElementalIDs = matchData.getListOfMonstersByType(5)
			fireElementalExists = len(fireElementalIDs)
			iceElementalIDs = matchData.getListOfMonstersByType(6)
			iceElementalExists = len(iceElementalIDs)

			if fireElementalExists and iceElementalExists:
				for e in fireElementalIDs:
					matchData.setDestroyBeforeAttackByID(e)
				for e in iceElementalIDs:
					matchData.setDestroyBeforeAttackByID(e)
				matchData.addLogEntry(p.ID, 10, 'effectFireElementalIceElementalCancel')
			
	def castSpellHaste(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castHasteNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castHasteCountered', targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellHaste(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.statuses['Haste'] < 9999:
			target.statusesNext['Haste'] = spell.duration
			matchData.addLogEntry(p.ID, 7, 'castHasteResolved', targetname = target.name)

	def castSpellTimeStop(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castTimeStopNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castTimeStopCountered', targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellTimeStop(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.statusesNext['TimeStop'] = 1
		matchData.addLogEntry(p.ID, 7, 'castTimeStopResolved', 
							targetname = target.name)

	def castSpellProtection(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5 ,'castProtectionNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castProtectionCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellProtection(self, spell, matchData):
		
		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.statuses['PShield'] < 9999:
			target.statuses['PShield'] = spell.duration
			matchData.addLogEntry(p.ID, 7, 'castProtectionResolved', 
							targetname = target.name)

	def castSpellResistHeat(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castResistHeatNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castResistHeatCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellResistHeat(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 2 and target.monsterType == 5:
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			matchData.addLogEntry(p.ID, 6, 'castResistHeatDestroysFireElemental')
		else:
			target.statuses['ResistHeat'] = spell.duration
			matchData.addLogEntry(p.ID, 7, 'castResistHeatResolved', 
							targetname = target.name)

	def castSpellResistCold(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castResistColdNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castResistColdCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellResistCold(self, spell, matchData):
		
		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 2 and target.monsterType == 6:
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			matchData.addLogEntry(p.ID, 6, 'castResistColdDestroysIceElemental')
		else:
			target.statuses['ResistCold'] = spell.duration
			matchData.addLogEntry(p.ID, 7, 'castResistColdResolved', 
							targetname = target.name)

	def castSpellMindSpell(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castMindSpellNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castMindSpellCountered', 
							targetname = target.name)
		elif target.affectedByPermanentMindspell():
			matchData.addLogEntry(p.ID, 6, 'castMindSpellOverridenByPermanent', 
							targetname = target.name, spellname = spell.name)
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn += 1

	def castSpellParalysis(self, spell, matchData):

		self.castSpellMindSpell(spell,matchData)

	def resolveSpellParalysis(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.statusesNext['Paralysis'] = spell.duration
		target.paralyzedByID = p.ID
		matchData.addLogEntry(p.ID, 8, 'castParalysisResolved', 
							targetname = target.name)

	def castSpellAmnesia(self, spell, matchData):

		self.castSpellMindSpell(spell,matchData)

	def resolveSpellAmnesia(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.statusesNext['Amnesia'] = spell.duration
		matchData.addLogEntry(p.ID, 8, 'castAmnesiaResolved', 
							targetname = target.name)

	def castSpellFear(self, spell, matchData):

		self.castSpellMindSpell(spell,matchData)

	def resolveSpellFear(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.statusesNext['Fear'] = spell.duration
		matchData.addLogEntry(p.ID, 8, 'castFearResolved', 
							targetname = target.name)

	def castSpellMaladroitness(self, spell, matchData):

		self.castSpellMindSpell(spell,matchData)

	def resolveSpellMaladroitness(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.statusesNext['Maladroitness'] = spell.duration
		matchData.addLogEntry(p.ID, 8, 'castMaladroitnessResolved', 
							targetname = target.name)

	def castSpellCharmMonster(self, spell, matchData):

		self.castSpellMindSpell(spell,matchData)

	def resolveSpellCharmMonster(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 1: #participant
			matchData.addLogEntry(p.ID, 8, 'castCharmMonsterWrongTargetType', 
							targetname = target.name, name = p.name)
		else:
			target.controllerID=caster.ID
			matchData.addLogEntry(p.ID, 8, 'castCharmMonsterResolved', 
							targetname = target.name, name = p.name)

	def castSpellCharmPerson(self, spell, matchData):

		self.castSpellMindSpell(spell,matchData)

	def resolveSpellCharmPerson(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 2: #monster
			matchData.addLogEntry(p.ID, 8, 'castCharmPersonWrongTargetType', 
							targetname = target.name, name = p.name)
		else:
			target.statusesNext['CharmPerson'] = 1
			#TODO
			#target.charmedByID = p.ID
			matchData.addLogEntry(p.ID, 8, 'castCharmPersonResolved', 
							targetname = target.name, name = p.name)

	def castSpellSickness(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castSicknessNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castSicknessCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellSickness(self, spell, matchData, sicknessType):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 2:
			monsterList.setDestroyEOT(spell.targetID)
			target.statuses[sicknessType] = 1
			#TODO move log to EOT effects?
			matchData.addLogEntry(p.ID, 9, 'effectSickness1', 
							targetname = target.name)
		else:
			target.statusesNext[sicknessType] = spell.duration
			#TODO move log to EOT effects?
			matchData.addLogEntry(p.ID, 9, 'castSicknessResolved', 
							targetname = target.name)

	def castSpellDisease(self, spell, matchData):

		self.castSpellSickness(spell,matchData)

	def resolveSpellDisease(self, spell, matchData):

		sicknessType='Disease'
		self.resolveSpellSickness(spell, matchData, sicknessType)

	def castSpellPoison(self, spell, matchData):

		self.castSpellSickness(spell, matchData)

	def resolveSpellPoison(self, spell, matchData):

		sicknessType='Poison'
		self.resolveSpellSickness(spell, matchData, sicknessType)

	def castSpellCureWounds(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castCureWoundsNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castCureWoundsCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellCureWounds(self, spell,matchData, healAmount):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.increaseHP(healAmount)
		matchData.addLogEntry(p.ID, 7, 'castCureWoundsResolved', 
							targetname = target.name)

	def castSpellCureLightWounds(self, spell, matchData):

		self.castSpellCureWounds(spell,matchData)

	def resolveSpellCureLightWounds(self, spell, matchData):

		healAmount = 1
		self.resolveSpellCureWounds(spell, matchData, healAmount)

	def castSpellCureHeavyWounds(self, spell, matchData):

		self.castSpellCureWounds(spell,matchData)

	def resolveSpellCureHeavyWounds(self, spell, matchData):

		healAmount=2
		self.resolveSpellCureWounds(spell, matchData, healAmount)

	def castSpellAntiSpell(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castAntiSpellNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castAntiSpellCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellAntiSpell(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 1: #participant
			target.statuses['AntiSpell'] = 1
			#target.setLastGestures(spell.targetID, '-', '-')
			matchData.addLogEntry(p.ID, 8, 'castAntiSpellResolved', 
							targetname = target.name)

	def castSpellBlindness(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castBlindnessNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castBlindnessCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellBlindness(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 1 and target.statuses['Blindness'] < 9999: #participant
			target.statusesNext['Blindness'] = spell.duration
			matchData.addLogEntry(p.ID, 8, 'castBlindnessResolved', 
							targetname = target.name)
		elif target.type == 2: #monster
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			matchData.addLogEntry(p.ID, 11, 'castBlindnessResolvedMonster', 
							targetname = target.name)

	def castSpellInvisibility(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castInvisibilityNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castInvisibilityCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellInvisibility(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 1 and target.statuses['Invisibility'] < 9999: #participant
			target.statusesNext['Invisibility'] = spell.duration
			matchData.addLogEntry(p.ID, 8, 'castInvisibilityResolved', 
							targetname = target.name)
		elif target.type == 2: #monster
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			matchData.addLogEntry(p.ID, 11, 'castInvisibilityResolvedMonster', 
							targetname = target.name)

	def castSpellPermanency(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castPermanencyAndDelayNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castPermanencyAndDelayCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellPermanency(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 1 and target.statuses['Permanency'] < 9999: #participant
			target.statusesNext['Permanency'] = spell.duration
			matchData.addLogEntry(p.ID, 7, 'castPermanencyAndDelayResolved', 
							targetname = target.name)

	def castSpellDelayEffect(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castPermanencyAndDelayNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castPermanencyAndDelayCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellDelayEffect(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 1 and target.statuses['DelayEffect'] < 9999: #participant
			target.statusesNext['DelayEffect'] = spell.duration
			matchData.addLogEntry(p.ID, 7, 'castPermanencyAndDelayResolved', 
							targetname = target.name)

	def castSpellRemoveEnchantment(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castRemoveEnchantmentNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castRemoveEnchantmentCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellRemoveEnchantment(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.removeEnchantments()
		if target.type == 1: #participant
			matchData.addLogEntry(p.ID, 8, 'castRemoveEnchantmentResolved', 
							targetname = target.name)
		elif target.type == 2: #monster
			monsterList.setDestroyEOT(spell.targetID)
			matchData.addLogEntry(p.ID, 11, 'castRemoveEnchantmentResolvedMonster', 
							targetname = target.name)

	def castSpellShield(self, spell, matchData):

		#TODO
		#the problem with this approach is that shields at newly summoned monsters miss
		#because the target is checked before monster is summoned
		#however we also need target to check for counterspell state
		#but mindspells check for counter before clashing, which is resonable
		#also our approach is that counter is not a part or resolve
		#this means that we should keep counter in cast function
		#but move nobody check to resolve function

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castShieldNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castShieldCountered')
		else:
			spell.resolve = 1

	def resolveSpellShield(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.statuses['PShield'] = 1
		matchData.addLogEntry(p.ID, 7, 'castShieldResolved', 
							targetname = target.name)

	def castSpellMagicMissile(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castMagicMissileNobody')
		#elif target.affectedByPShield():
		#	matchData.addLogEntry(p.ID, 10, 'castMagicMissileCountered', 
		#					targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellMagicMissile(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.affectedByPShield():
			matchData.addLogEntry(p.ID, 9, 'castMagicMissileCountered', 
							targetname = target.name)
		else:
			target.decreaseHP(1)
			matchData.addLogEntry(p.ID, 9, 'castMagicMissileResolved', 
							targetname = target.name)

	def castSpellCauseWounds(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castCauseWoundsNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castCauseWoundsCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellCauseWounds(self, spell,matchData,damageAmount):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(damageAmount)
		matchData.addLogEntry(p.ID, 9, 'castCauseWoundsResolved', 
							targetname = target.name)

	def castSpellCauseLightWounds(self, spell, matchData):

		self.castSpellCauseWounds(spell,matchData)

	def resolveSpellCauseLightWounds(self, spell, matchData):

		damageAmount = 2
		self.resolveSpellCauseWounds(spell, matchData, damageAmount)

	def castSpellCauseHeavyWounds(self, spell, matchData):

		castSpellCauseWounds(spell,matchData)

	def resolveSpellCauseHeavyWounds(self, spell, matchData):

		damageAmount = 3
		self.resolveSpellCauseWounds(spell, matchData, damageAmount)

	def castSpellFireball(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castFireballNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castFireballCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def resolveSpellFireball(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 2 and target.monsterType == 6:
			matchData.setDestroyBeforeAttackByID(spell.targetID)
			matchData.addLogEntry(p.ID, 11, 'castFireballIceElemental')
		elif target.statuses['ResistHeat'] == 0:
			target.decreaseHP(5)
			matchData.addLogEntry(p.ID, 9, 'castFireballResolved', 
							targetname = target.name)
		else:
			matchData.addLogEntry(p.ID, 7, 'castFireballResistHeat', 
							targetname = target.name)

	def castSpellLightningThingie(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castLightningBoltNobody')
		elif target.affectedByMShield():
			matchData.addLogEntry(p.ID, 10, 'castLightningBoltCountered', 
							targetname = target.name)
		else:
			spell.resolve = 1

	def castSpellLightningBolt(self, spell, matchData):

		self.castSpellLightningThingie(spell,matchData)

	def resolveSpellLightningBolt(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		target.decreaseHP(5)
		matchData.addLogEntry(p.ID, 9, 'castLightningBoltResolved', 
							targetname = target.name)

	def castSpellClapOfLightning(self, spell, matchData):

		self.castSpellLightningThingie(spell,matchData)

	def resolveSpellClapOfLightning(self, spell, matchData):

		caster=getActorByID(spell.casterID)
		if caster.stateCastClapOfLightning == 0:
			target = matchData.getActorByID(spell.targetID)
			target.decreaseHP(5)
			matchData.addLogEntry(p.ID, 9, 'castLightningBoltResolved', 
							targetname = target.name)
			caster.stateCastClapOfLightning += 1
		else:
			matchData.addLogEntry(p.ID, 10, 'castClapOfLightningFizzle',
							name = caster.name)

	def castSpellFingerOfDeath(self, spell, matchData):

		target = self.checkSpellTarget(spell, matchData, 1, 1, 1, 1, 1, 1)
		p = matchData.getParticipantByID(spell.casterID)

		if target is None:
			matchData.addLogEntry(p.ID, 5, 'castFingerOfDeathNobody')
		else:
			spell.resolve = 1

	def resolveSpellFingerOfDeath(self, spell, matchData):

		target = matchData.getActorByID(spell.targetID)
		p = matchData.getParticipantByID(spell.casterID)

		if target.type == 2:
			monsterList.setDestroyEOT(spell.targetID)
		elif target.type == 1:
			participantList.setDestroyEOT(spell.targetID)
		matchData.addLogEntry(p.ID, 9, 'castFingerOfDeathResolved', 
						targetname = target.name)		

	def castSpellFireStorm(self, spell, matchData):

		spell.resolve = 1
		caster = matchData.getParticipantByID(spell.casterID)
		caster.stateFireStormsThisTurn += 1

	def resolveSpellFireStorm(self, spell, matchData):

		caster=matchData.getParticipantByID(spell.casterID)
		target = None
		if spell.targetID > 0:
			target = matchData.getParticipantByID(spell.targetID)
		if target is not None:
			targetname = target.name
		else:
			targetname = matchData.getTextStingsByCode('nameNobody')

		matchData.addLogEntry(caster.ID, 9, 'castGeneral', 
								name = caster.name, spellname = spell.name, 
								targetname = targetname)
		matchData.addLogEntry(caster.ID, 9, 'castFireStormResolved')
		for p in matchData.participantList:
			if p.isAlive:
				if p.affectedByResistHeat():
					matchData.addLogEntry(caster.ID, 9, 'effectResistFire', 
									name = p.name)
				else:	
					p.decreaseHP(5)
					matchData.addLogEntry(caster.ID, 9, 'effectFireStormDamaged',
									targetname = p.name)		
		for m in matchData.monsterList:
			if m.isAlive:
				if m.affectedByResistHeat():
					matchData.addLogEntry(caster.ID,9, 'effectResistFire', 
									name = m.name)
				else:	
					m.decreaseHP(5)
					matchData.addLogEntry(caster.ID, 9, 'effectFireStormDamaged', 
									targetname = m.name)		

	def castSpellIceStorm(self, spell, matchData):

		spell.resolve = 1
		caster = matchData.getParticipantByID(spell.casterID)
		caster.stateIceStormsThisTurn += 1

	def resolveSpellIceStorm(self, spell, matchData):

		caster = matchData.getParticipantByID(spell.casterID)

		target = None
		if spell.targetID > 0:
			target = matchData.getParticipantByID(spell.targetID)
		if target is not None:
			targetname = target.name
		else:
			targetname = matchData.getTextStingsByCode('nameNobody')

		matchData.addLogEntry(caster.ID, 9, 'castGeneral', 
								name = caster.name, spellname = spell.name, 
								targetname = targetname)
		matchData.addLogEntry(caster.ID, 9, 'castIceStormResolved')

		for p in matchData.participantList:
			if p.isAlive:
				if p.affectedByResistCold():
					matchData.addLogEntry(caster.ID, 9, 'effectResistCold', 
									name = p.name)
				else:	
					p.decreaseHP(5)
					matchData.addLogEntry(caster.ID, 9, 'effectIceStormDamaged', 
									targetname = p.name)		
		for m in matchData.monsterList:
			if m.isAlive:
				if m.affectedByResistCold():
					matchData.addLogEntry(caster.ID, 9, 'effectResistCold', 
									name = m.name)
				else:	
					m.decreaseHP(5)
					matchData.addLogEntry(caster.ID, 9, 'effectIceStormDamaged', 
									targetname = m.name)		
