# match, turn, actorID (participant or monster), type
'''
01 gestures #CCCCCC

02 spellcast #88FF88

03 successfull summons #FF88FF
04 successfull elem summons #FFAA00
05 monsters summoned at nobody, attacks at not summoned monsters #FFCC00

06 attack orders, attacks at nobody, invis disappears and reappears #FFFFFF

07 shield effects (mmirror,dispel,shield), heals #88FFFF
08 mindspell effects #FFFF88
09 damage, poison, disease #FF8888
10 monsters attack nobody, deflected attacks, ClapOfLightning fizzles  #88AAFF

11 monster death, surrender, player death #FF6666
12 victory, draw #FFFFFF bold
'''

warlocksStringsEN = {

'gestureN': '{name} makes no gesture with his {handname} hand.',
'gestureC': '{name} claps.',
'gestureC2': '{name} flailingly half-claps with his {handname} hand.',
'gestureD': '{name} points the digit of his {handname} hand.',
'gestureF': '{name} wiggles the fingers of his {handname} hand.',
'gestureP': '{name} proffers the palm of his {handname} hand.',
'gestureS': '{name} snaps the fingers of his {handname} hand.',
'gestureW': '{name} waves his {handname} hand.',
'gestureT': '{name} stabs with his {handname} hand.',

'resultActorDies': '{name} dies.',
'resultActorSurrenders': '{name} surrenders.',
'resultActorSuicides': "{name} stops his heart through force of will alone.",
'resultActorVictorious': '{name} is victorious!',
'resultDraw': 'No Warlocks remaining. An ignominious end to a battle.',

'effectParalysis1': "{targetname}'s {handname} hand is paralyzed.",
'effectParalysis2': "{targetname} can't move to attack.",
'effectAmnesia1': "{targetname} forgets what he's doing, and makes the same gestures as last round!",
'effectAmnesia2': "{targetname} forgets to attack anyone.",
'effectFear1': "{targetname} quakes in fear!",
'effectFear2': "{targetname} is too scared to attack.",
'effectMaladroitness1': "{targetname} is rendered maladroit!",
'effectMaladroitness2': "{targetname} tries to attack, but trips on its feet.",
'effectCharmPerson1': "{targetname} is charmed into making the wrong gesture with his {handname} hand.",

'effectMindSpellCancel': '{targetname} shakes his head and regains control, as enchantments cancel each other out.',

'effectPermanency': '{name} attempts to make the spell permanent!',
'effectDelaySpell': '{name} banks a spell for later.',

'effectResistFire': "{name} basks in the fiery heat.",
'effectResistCold': "{name} enjoys the icy chill.",
'effectShieldFromElemental': "{attackname}'s shield keeps the {name} at bay.",
'effectShieldFromMonster': "{name} attacks {attackname}, but is deflected by a shield.",

'effectFireStormIceStormCancel': 'Fire and Ice storms cancel each other out, leaving just a gentle breeze.',
'effectFireStormIceElementalCancel': 'Ice Elemental melts, calming and cooling the Fire Storm.',
'effectIceStormFireElementalCancel': 'The Fire Elemental melts the oncoming Ice Storm, and is destroyed by the ensuing water.',
'effectElementalAbsorbedByStorm': 'The {name} flies away with the storm.',
'effectFireElementalIceElementalCancel': 'Opposing Elementals destroy each other!',
'effectFireElementalsMerge': 'Fire Elementals merge into one.',
'effectIceElementalsMerge': 'Ice Elementals merge into one.',

'attackOrder': "{name} orders {targetname} to attack {attackname}.",
'attackMissesBlindness': "{name} attacks {attackname} but misses due to Blindness.",
'attackMissesInvisibility': "{name} attacks {attackname} but misses due to Invisibility.",
'attackMissesNobody': "{name} wanders around aimlessly.",

'damagedByFireElem': "{attackname} is burnt for {damage} damage.",
'damagedByIceElem': "{attackname} is frozen for {damage} damage.",
'damagedByMonster': "{name} attacks {attackname} for {damage} damage.",

'castGeneral': "{name} casts {spellname} at {targetname}.",
'castGeneralNobody': "{name} casts {spellname} at nobody.",
'castGeneralMissesBlindness': "{name} casts {spellname} at {targetname} but misses due to blindness.",
'castGeneralMissesBlindness': "{name} casts {spellname} at {targetname} but misses due to invisibility.",
'castGeneralReflectMissesInvisibility': "{name} reflects {spellname} at {targetname} but misses due to blindness.",
'castGeneralReflectMissesInvisibility': "{name} reflects {spellname} at {targetname} but misses due to invisibility.",
'castGeneralDoubleMagicMirror': "{name} casts {spellname} at {targetname}. The spell bounces between Magic Mirrors until it is gone.",
'castgeneralMagicMirrorSuccess': "{name} casts {spellname} at {targetname}. The spell bounces off Magic Mirror back to {name}.",

'castDispelMagicResolved': "All magical effects are erased! All other spells fail!",
'castCounterSpellNobody': "A Counter Spell drifts away aimlessly.",
'castCounterSpellResolved': "{targetname} is covered by a magical glowing shield.",
'castMagicMirrorNobody': "A Magic Mirror dissipates into the air.",
'castMagicMirrorCountered': "{name}'s Magic Mirror is absorbed into a glow.",
'castMagicMirrorResolved': "{targetname} is covered by a reflective shield.",
'CastSummonMonsterNobody': 'A summoned creature, finding no master, returns from whence it came.',
'castSummonMonsterCountered': "{name}'s {targetname} is absorbed into a Counterspell glow.",
'castSummonMonsterResolved': "{targetname} is summoned to serve {name}",
'castFireElementalResolved': "A Fire Elemental appears in a furious roar of flame!",
'castIceElementalResolved': "An Ice Elemental appears in a sudden rush of arctic wind!",
'castHasteNobody': '',
'castHasteCountered': "{targetname} shield sparkles rapidly for a moment.",
'castHasteResolved': "{targetname} speeds up!",
'castTimeStopNobody': '',
'castTimeStopCountered': "{targetname} shield looks thicker for a moment, then fades back.",
'castTimeStopResolved': "{targetname} flickers out of time!",
'castProtectionNobody': '',
'castProtectionCountered': "{targetname}'s shield looks momentarily more solid.",
'castProtectionResolved': "{targetname} is surrounded by a thick shimmering shield.",
'castResistHeatNobody': '',
'castResistHeatCountered': "{targetname}'s shield looks thicker for a moment, then fades back.",
'castResistHeatResolved': "{targetname} is covered in a coat of sparkling frost.",
'castResistHeatDestroysFireElemental': 'Fire Elemental is destroyed by a Resist Heat spell.',
'castResistColdNobody': '',
'castResistColdCountered': "{targetname}'s shield looks thicker for a moment, then fades back.",
'castResistColdResolved': "{targetname} is covered by a warm glow.",
'castResistColdDestroysIceElemental': 'Ice Elemental is destroyed by a Resist Cold spell.',
'castMindSpellNobody': "The haze of an enchantment spell drifts aimlessly over the circle, and dissipates.",
'castMindSpellCountered': "'s shield blurs for a moment.",
'castMindSpellOverridenByPermanent': "The permanent mindspell on {targetname} overrides the {name} effect.",
'castParalysisResolve': "{targetname}'s hands start to stiffen.",
'castAmnesiaResolve': "{targetname} starts to look blank.",
'castFearResolve': "{targetname} cringes in fear.",
'castMaladroitnessResolve': "{targetname} starts to lose coordination.",
'castCharmMonsterWrongTargetType': "{targetname} ignores {name}'s appeal to his baser instincts.",
'castCharmMonsterResolve': "{targetname} looks, glassy-eyed, at {name}",
'castCharmPersonWrongTargetType': "{targetname} appears unaffected by {name}'s intellectual charms.",
'castCharmPersonResolve': "{targetname} looks intrigued by {name}.",
'castSicknessNobody': "",
'castSicknessCountered': "{targetname}'s shield turns a greenish hue for a moment.",
'castSicknessResolve': "{name} starts to look sick.",
'castCureWoundsNobody': "",
'castCureWoundsCountered': "Tiny holes in {targetname}'s shield are sealed up.",
'castCureWoundsResolved': "{targetname} is healed.",
'castAntiSpellNobody': "",
'castAntiSpellCountered': "{targetname}'s shield fizzles slightly.",
'castAntiSpellResolved': "{targetname}'s half-done spells fizzle and die.",
'castBlindnessNobody': "",
'castBlindnessCountered': "{targetname}'s shield disappears for a moment.",
'castBlindnessResolved': "Scales start to grow over {targetname}'s eyes!",
'castBlindnessResolvedMonster': "{targetname} is hit by a Blindness spell, and is annihilated by the magical overload.",
'castInvisibilityNobody': "",
'castBlindnessCountered': "{targetname}'s shield disappears for a moment.",
'castBlindnessResolved': "{targetname} begins to shimmer.",
'castBlindnessResolvedMonster': "{targetname} is hit by an Invisibility spell, and is annihilated by the magical overload.",
'castPermanencyAndDelayNobody': "",
'castPermanencyAndDelayCountered': "{targetname}'s shield intensified momentarily.",
'castPermanencyAndDelayResolved': "{targetname} begins glowing faintly.",
'castRemoveEnchantmentNobody': "",
'castRemoveEnchantmentCountered': "{targetname}'s shield flickers, but remains firm.",
'castRemoveEnchantmentResolved': "{targetname}'s surrounding magical energies are grounded.",
'castShieldNobody': "The shimmer of a shield briefly covers the circle, then dissolves.",
'castShieldCountered': "",
'castShieldResolved': "{targetname} is covered by a shimmering shield.",
'castMagicMissileNobody': "A magic missile flies off into the distance.",
'castMagicMissileCountered': "A magic missile bounces off {targetname}'s shield.",
'castMagicMissileResolved': "{targetname} is hit by a Magic Missile, for 1 damage.",
'castCauseWoundsNobody': "",
'castCauseWoundsCountered': "Holes open up in {targetname}'s shield, but then close up again.",
'castCauseWoundsResolved': "Wounds appear all over {targetname}'s body!",
'castFireballNobody': "A fireball flies into the distance and burns itself out.",
'castFireballCountered': "A fireball strikes, and flames roar all around {targetname}'s shield.",
'castFireballResolved': "A fireball strikes {targetname}, burning him for 5 damage.",
'castFireballResistHeat': "A fireball strikes, and flames roar around {targetname}. He stands calmly in the inferno.",
'castLightningBoltNobody': "A bolt of lightning arcs to the ground.",
'castLightningBoltCountered': "Lightning sparks all around {targetname}'s shield.",
'castLightningBoltResolved': "{targetname} is hit by a bolt of lightning, for 5 damage.",
'castClapOfLightningFizzle': "{name} tries to cast Clap of Lightning, but doesn't have the charge for it.",
'castFingerOfDeathNobody': "",
'castFingerOfDeathResolved': "is touched with the Finger of Death.",
'castFireStormResolved': "A Fire Storm rages through the circle!",
'castIceStormResolved': "An Ice Storm rages through the circle!",

'effectFireStormResistHeat': "{targetname} basks in the heat of the Fire Storm.",
'effectFireStormDamaged': "{targetname} is burnt in the raging Fire Storm, for 5 damage.",
'effectIceStormResistHeat': "{targetname} looks comfortable in the cooling Ice Storm.",
'effectIceStormDamaged': "{targetname} is frozen by the raging Ice Storm, for 5 damage.",
 
'effectSickness1': "{name} starts coughing up blood.",
'effectSickness2': "{name} staggers weakly.",
'effectSickness3': "{name} is sweating feverishly",
'effectSickness4': "{name} is having difficulty breathing.",
'effectSickness5': "{name} is looking pale.",
'effectSickness6': "{name} is a bit nauseous.",
'effectBlindness1': "{name}'s eyes are covered with scales!",
'effectBlindness2': "The scales are removed from {name}'s eyes.",
'effectInvisibility1': "There is a flash, and {name} disappears!",
'effectInvisibility2': "{name} fades back into visibility.",

}