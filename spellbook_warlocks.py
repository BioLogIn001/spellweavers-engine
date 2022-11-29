#from class_spell import SpellStack, SpellBook, 
from class_spell import SpellBook
from class_spell import checkSpellTarget
#from class_actor import Actor
from class_warlocks_actor import WarlocksActors, WarlocksMonster
from class_warlocks_spellstack import WarlocksSpellStack
import random
from functions_output import *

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
		p=matchActors.getActorByID(participantID)
		if p.stateDelayedSpell:
			spellStack.add(p.stateDelayedSpell)

	def castSpellDispelMagic(self,spell):
		
		target = checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced
		spell.resolve = 1

	def resolveSpellDispelMagic(self,spell):

		target=matchActors.getActorByID(spell.targetID)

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
		
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if not target: #cast at nobody
			log('A Counter Spell drifts away aimlessly.')
		else: #cast at target
			spell.resolve = 1

	def resolveSpellCounterSpell(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		log(target.name+' is covered by a magical glowing shield.')
		target.statuses['PShield']=1
		target.statuses['MShield']=1

	def castSpellMagicMirror(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,0) #technically MMirror status should not check unless somehow perm MMirror is introduced

		if not target:
			log('A Magic Mirror dissipates into the air.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s Magic Mirror is absorbed into a glow.")
		else: #cast at target
			spell.resolve = 1

	def resolveSpellMagicMirror(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		log(target.name+' is covered by a reflective shield.')
		target.statuses['MagicMirror']=1

	def castSpellSummonGoblin(self,spell):

		#monsterType=1
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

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
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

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
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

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
		target=checkSpellTarget(spell,matchActors,currentTurn,1,0,1,1,1,1) #you can't target monsters at monsters summoned with hands this turn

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

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+' shield sparkles rapidly for a moment.')
		else:
			spell.resolve = 1

	def resolveSpellHaste(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Haste']=3
		log(target.name+' speeds up!')

	def castSpellTimeStop(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+' shield looks thicker for a moment, then fades back.')
		else:
			spell.resolve = 1

	def resolveSpellTimeStop(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['TimeStop']=1
		log(target.name+' flickers out of time!')

	def castSpellProtection(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield looks momentarily more solid.")
		else:
			spell.resolve = 1

	def resolveSpellProtection(self,spell):
		
		target=matchActors.getActorByID(spell.targetID)
		target.statuses['PShield']=3
		log(target.name+' is surrounded by a thick shimmering shield.')

	def castSpellResistHeat(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield looks thicker for a moment, then fades back.")
		else:
			spell.resolve = 1

	def resolveSpellResistHeat(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==5:
			#TODO A Resist Heat cast directly on a fire elemental will destroy it before it can attack that turn, but there is no effect on ice elementals.
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log('Fire Elemental is destroyed by a Resist Heat spell.')
			pass
		else:
			target.statuses['ResistHeat']=9999
			log(target.name+' is covered in a coat of sparkling frost.')

	def castSpellResistCold(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield looks thicker for a moment, then fades back.")
		else:
			spell.resolve = 1

	def resolveSpellResistCold(self,spell):
		
		target=matchActors.getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==6:
			#TODO A Resist Cold cast directly on a ice elemental will destroy it before it can attack that turn, but there is no effect on fire elementals.
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log('Ice Elemental is destroyed by a Resist Cold spell.')
			pass
		else:
			target.statuses['ResistCold']=9999
			log(target.name+' is covered by a warm glow.')

	def castSpellParalysis(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellParalysis(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Paralysis']=1
		target.paralyzedByID=caster.ID
		log(target.name+"'s hands start to stiffen.")

	def castSpellAmnesia(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellAmnesia(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Amnesia']=1
		log(target.name+" starts to look blank.")

	def castSpellFear(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellFear(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Fear']=1
		log(target.name+" cringes in fear.")

	def castSpellMaladroitness(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellMaladroitness(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['Maladroitness']=1
		log(target.name+" starts to lose coordination.")

	def castSpellCharmMonster(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellCharmMonster(self,spell):

		target=matchActors.getActorByID(spell.targetID)

		if target.actorType==1: #participant
			log(target.name+" ignores "+caster.name+"'s appeal to his baser instincts.")
		else:
			target.controllerID=caster.ID
			log(target.name+" looks, glassy-eyed, at "+caster.name+".")

	def castSpellCharmPerson(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.')
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield blurs for a moment.")
		else:
			spell.resolve = 1
			target.stateMindSpellsThisTurn+=1

	def resolveSpellCharmPerson(self,spell):

		target=matchActors.getActorByID(spell.targetID)

		if target.actorType==2: #monster
			log(target.name+" appears unaffected by "+caster.name+"'s intellectual charms.")
		else:
			target.stateMindSpellsThisTurn+=1
			target.statuses['CharmPerson']=1
			target.charmedByID=caster.ID
			target.controllerID=caster.ID
			log(target.name+" looks intrigued by "+caster.name+".")

	def castSpellDisease(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellDisease(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+' starts coughing up blood.')
		else:
			target.statuses['Disease']=6
			log(target.name+" starts to look sick.")

	def castSpellPoison(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield turns a greenish hue for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellPoison(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==2:
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+' starts coughing up blood.')
		else:
			target.statuses['Poison']=6
			log(target.name+" starts to look sick.")

	def castSpellCureLightWounds(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1

	def resolveSpellCureLightWounds(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.increaseHP(1)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		log(target.name+" is healed.")

	def castSpellCureHeavyWounds(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Tiny holes in "+target.name+"'s shield are sealed up.")
		else:
			spell.resolve = 1

	def resolveSpellCureHeavyWounds(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.increaseHP(2)
		if target.HP>target.maxHP:
			target.HP=target.maxHP
		target.statuses['Disease']=0
		log(target.name+" is healed.")

	def castSpellAntiSpell(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield fizzles slightly.")
		else:
			spell.resolve = 1

	def resolveSpellAntiSpell(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1: #participant
			#TODO replace last gestures in LH and RH with '-
			log(target.name+"'s half-done spells fizzle and die.")

	def castSpellBlindness(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield disappears for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellBlindness(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['Blindness']=3
			log("Scales start to grow over "+target.name+"'s eyes!")
		elif target.type==2: #monster
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log(target.name+" is hit by a Blindness spell, and is annihilated by the magical overload.")

	def castSpellInvisibility(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield disappears for a moment.")
		else:
			spell.resolve = 1

	def resolveSpellInvisibility(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['Invisibility']=3
			log(target.name+" begins to shimmer.")
		elif target.type==2: #monster
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log(target.name+" is hit by an Invisibility spell, and is annihilated by the magical overload.")

	def castSpellPermanency(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield intensified momentarily.")
		else:
			spell.resolve = 1

	def resolveSpellPermanency(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['Permanency']=3
			log(target.name+" begins glowing faintly.")

	def castSpellDelayEffect(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"'s shield intensified momentarily.")
		else:
			spell.resolve = 1

	def resolveSpellDelayEffect(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		if target.type==1: #participant
			target.statuses['DelayEffect']=3
			log(target.name+" begins glowing faintly.")

	def castSpellRemoveEnchantment(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log(target.name+"s shield flickers, but remains firm.")
		else:
			spell.resolve = 1

	def resolveSpellRemoveEnchantment(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.removeEnchantments()
		if target.type==1: #participant
			target.statuses['DelayEffect']=3
			log(target.name+" begins glowing faintly.")
		elif target.type==2: #monster
			monsterList.setDestroyEOT(spell.targetID)
			log(target.name+" is hit by Remove Enchantment, and starts coming apart at the seams.")

	def castSpellShield(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('The shimmer of a shield briefly covers the circle, then dissolves.')
		elif target.statuses['MShield']>0:
			#log('No text')
			pass
		else:
			spell.resolve = 1

	def resolveSpellShield(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.statuses['PShield']=1
		log(target.name+" is covered by a shimmering shield.")

	def castSpellMagicMissile(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A magic missile flies off into the distance.')
		elif target.statuses['PShield']>0:
			log("A magic missile bounces off "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellMagicMissile(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(1)
		log(target.name+" is hit by a Magic Missile, for 1 damage.")

	def castSpellCauseLightWounds(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1

	def resolveSpellCauseLightWounds(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(2)
		log("Wounds appear all over "+target.name+"'s body!")

	def castSpellCauseHeavyWounds(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		elif target.statuses['MShield']>0:
			log("Holes open up in "+target.name+"'s shield, but then close up again.")
		else:
			spell.resolve = 1

	def resolveSpellCauseHeavyWounds(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(3)
		log("Wounds appear all over "+target.name+"'s body!")

	def castSpellFireball(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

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
		target=matchActors.getActorByID(spell.targetID)
		if target.type==2 and target.monsterType==6:
			monsterList.setDestroyBeforeAttack(spell.targetID)
			log('Ice Elemental is destroyed by a Fireball spell.')
		elif target.statuses['ResistHeat']==0:
			target.decreaseHP(5)
			log("A fireball strikes "+target.name+", burning him for 5 damage.")
		else:
			log("A fireball strikes, and flames roar around "+target.name+". He stands calmly in the inferno.")

	def castSpellLightningBolt(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellLightningBolt(self,spell):

		target=matchActors.getActorByID(spell.targetID)
		target.decreaseHP(5)
		log(target.name+" is hit by a bolt of lightning, for 5 damage.")

	def castSpellClapOfLightning(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			log('A bolt of lightning arcs to the ground.')
		elif target.statuses['MShield']>0:
			log("Lightning sparks all around "+target.name+"'s shield.")
		else:
			spell.resolve = 1

	def resolveSpellClapOfLightning(self,spell):

		caster=getActorByID(spell.casterID)
		if caster.stateCastClapOfLightning==0:
			target=matchActors.getActorByID(spell.targetID)
			target.decreaseHP(5)
			log(target.name+" is hit by a bolt of lightning, for 5 damage.")
			caster.stateCastClapOfLightning+=1
		else:
			log(target.name+" tries to cast Clap of Lightning, but doesn't have the charge for it.")

	def castSpellFingerOfDeath(self,spell):

		target=checkSpellTarget(spell,matchActors,currentTurn,1,1,1,1,1,1)

		if not target:
			#log('No text')
			pass
		else:
			spell.resolve = 1

	def resolveSpellFingerOfDeath(self,spell):

		target=matchActors.getActorByID(spell.targetID)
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

#this was in warlock monsters class needs moving

def destroyMonstersBeforeAttack(matchActors):
	for m in matchActors.monsterList:
		if m.isAlive and m.destroyBeforeAttack:
			m.isAlive=0

def destroyMonstersEOT(matchActors):
	for m in matchActors.monsterList:
		if m.isAlive and m.destroyEOT:
			m.isAlive=0

def giveAttackOrders(matchActors,playerOrders):

	for participantID in playerOrders:
		if playerOrders[participantID]['attackOrders']:
			for ID in playerOrders[participantID]['attackOrders']:
				if ID>100: #order to existing monster
					m=matchActors.getMonsterByID(ID)
				elif 10<ID<100: #order to a hand
					m=matchActors.getMonsterByTurnAndHand(currentTurn,ID)
				if m and m.controllerID==participantID:
					m.attackID=playerOrders[participantID]['attackOrders'][ID]
					controller=matchActors.getParticipantByID(m.controllerID)
					target=matchActors.getActorByID(m.attackID)
					log(controller.name+" orders " + m.name + " to attack " + target.name)

def attackAction(a, d): #attacker,defender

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
					log(m.name+' attacks '+target.name+' but misses due to Blindness.')
				elif  target.statuses['Invisibility']>0:
					log(m.name+' attacks '+target.name+' but misses due to Invisibility.')
				else:
					attackAction(m,target)
			else:
				log(m.name+' wanders around aimlessly.')

def tmpInitMatchActors():

	matchPlayersInit=[
{'playerID': 123, 'playerName': 'BioLogIn', 'teamID': 1},
{'playerID': 445, 'playerName': 'TestFoe', 'teamID': 2}
]
	for p in matchPlayersInit:
		matchActors.addParticipant(p['playerID'], p['playerName'], p['teamID'])

	matchCreaturesInit=[
{'controllerID': 1, 'monsterType': 2, 'summonerID': 1, 'summonerHandID': 11, 'summonTurn': 4, 'attackID': 2},
{'controllerID': 2, 'monsterType': 1, 'summonerID': 2, 'summonerHandID': 22, 'summonTurn': 3, 'attackID': 1}
]

	for c in matchCreaturesInit:
		matchActors.addMonster(c['controllerID'], c['monsterType'], c['summonerID'], c['summonerHandID'], c['summonTurn'], c['attackID'])

def tmpMakeTurn():

	ordersTurn = {
1: {
	'matchID': 123,
	'turnNum': 6,
	'participantID': 1,
	'gesturesLH': 'DDDDSWD', #consider gesture orders parsed and attached for now
	'gesturesRH': 'DDDDDDD',
	'orderSpellLH': -1,
	'orderSpellRH': -1,
	'orderTargetLH': -1,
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
	'orderTargetLH': -1,
	'orderTargetRH': -1,
	'castDelayedSpell': 0,
	'attackOrders': {21: -1, 22: -1}
}
}

	currentSpellBook=WarlocksSpellBook()

	spellStack=WarlocksSpellStack()

	for participantID in ordersTurn:
		matchedSpells=currentSpellBook.matchSpellPattern(ordersTurn[participantID]['gesturesLH'],ordersTurn[participantID]['gesturesRH'])
		spellStack.selectSpellsForStack(matchedSpells,ordersTurn[participantID],matchActors,currentTurn)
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

	spellStack.checksBeforeResolution(currentSpellBook,matchActors)

	spellStack.resolve(currentSpellBook)

	spellStack.checksAfterResolution(matchActors)

	destroyMonstersBeforeAttack(matchActors)

	giveAttackOrders(matchActors,ordersTurn)

	attackPhase(matchActors)

	matchActors.checksAfterCombat()

	destroyMonstersEOT(matchActors)

matchActors=WarlocksActors()

currentTurn=6

tmpInitMatchActors()

print('Turn ',currentTurn,' starts.')
matchActors.printMatchActorsStatus()

tmpMakeTurn()

print('Turn ',currentTurn,' ends.')
matchActors.printMatchActorsStatus()
