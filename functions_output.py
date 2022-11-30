from loc_warlocks_en import warlocksStringsEN

#TODO this should be actually logged with casterID to preserve visibility and message type for colour - need to list types and colours first
def log(str):
	print(str)

def log2(matchID,turnNum,actorID,strType,strCode,name='',targetname='',handname='',damage=''):

	if strCode not in warlocksStringsEN:
		return

	#save matchID,turnNum,actorID
	strf=warlocksStringsEN[strCode].format(name=name,targetname=targetname,damage=damage,handname=handname)
	#style with strType
	print(strf)


# match, turn, actorID (participant or monster), type
'''
gestures #CCCCCC

spellcast #88FF88

successfull summons #FF88FF
successfull elem summons #FFAA00
monsters summoned at nobody, attacks at not summoned monsters #FFCC00

attack orders, attacks at nobody, invis disappears and reappears #FFFFFF

shield effects (mmirror,dispel,shield), heals #88FFFF
mindspell effects #FFFF88
damage, poison, disease #FF8888
monsters attack nobody, deflected attacks, ClapOfLightning fizzles  #88AAFF

monster death, surrender, player death #FF6666
victory, draw #FFFFFF bold
'''

def dprint(*args):
	print('!',*args)

def gestureLog(name,gestureLH,gestureRH):
	textLH=''
	textRH=''

	if gestureLH=='C' and gestureRH=='C':
		textLH=name+' claps.'
		return (textLH,textRH)

	match gestureLH:
		case '-':
			textLH=' makes no gesture with his left hand.'
		case 'C':
			textLH=' flailingly half-claps with his left hand.'
		case 'D':
			textLH=' points the digit of his left hand.'
		case 'F':
			textLH=' wiggles the fingers of his left hand.'
		case 'P':
			textLH=' proffers the palm of his left hand.'
		case 'S':
			textLH=' snaps the fingers of his left hand.'
		case 'W':
			textLH=' waves his left hand.'
		case '>':
			textLH=' stabs with his left hand.'

	match gestureRH:
		case '-':
			textRH=' makes no gesture with his right hand.'
		case 'C':
			textRH=' flailingly half-claps with his right hand.'
		case 'D':
			textRH=' points the digit of his right hand.'
		case 'F':
			textRH=' wiggles the fingers of his right hand.'
		case 'P':
			textRH=' proffers the palm of his right hand.'
		case 'S':
			textRH=' snaps the fingers of his right hand.'
		case 'W':
			textRH=' waves his right hand.'
		case '>':
			textRH=' stabs with his right hand.'
	textLH=name+textLH
	textRH=name+textRH
	return (textLH,textRH)
