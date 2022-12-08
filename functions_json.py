import json


class Order:

	def __init__(self):

		self.matchID = 0,
		self.turnNum = 0,
		self.participantID = 0,

		self.gestureLH = '',
		self.gestureRH = '',
		self.orderSpellLH = -1,
		self.orderSpellRH = -1,
		self.orderTargetLH = -1,
		self.orderTargetRH = -1,

		self.paralyzeHandID = -1
		self.charmHandID = -1

		self.castDelayedSpell = 0,
		self.makeSpellPermanent = 0,
		self.commitSuicide = 0,
		
		self.attackOrders = {}

	def printOrderData(self):

		print(vars(self))

class Orders:

	def __init__(self, filename):

		self.orders = []
		self.filename = filename

	def loadRawOrdersFromJSON(self):

		with open(self.filename, 'r') as f:
			data = json.load(f)
		return data

	def searchOrders(self, matchID, turnNum, participantID):

		for order in self.orders:
			if ((order.matchID == matchID) 
					and (order.turnNum == turnNum)
					and (order.participantID == participantID)):
				return order
		return None

	def validateOrders(self, data, matchID, turnNum, validParticipantIDs, validGestures, validSpellIDs):

		for o in data:

			if ('matchID' not in data[o]):
				continue
			else: 
				matchIDt = int(data[o]['matchID'])
			if ('turnNum' not in data[o]):
				continue
			else: 
				turnNumt = int(data[o]['turnNum'])
			if ('participantID' not in data[o]):
				continue
			else: 
				participantIDt = int(data[o]['participantID'])

			if (matchIDt != matchID) or (turnNumt != turnNum) or (participantIDt not in validParticipantIDs):
				continue

			newOrder = Order()
			newOrder.matchID = matchIDt
			newOrder.turnNum = turnNumt
			newOrder.participantID = participantIDt
			
			if ('gestureLH' not in data[o]) or (data[o]['gestureLH'][0] not in validGestures):
				newOrder.gestureLH = '-'
			else:
				newOrder.gestureLH = data[o]['gestureLH'][0]

			if ('gestureRH' not in data[o]) or (data[o]['gestureRH'][0] not in validGestures):
				newOrder.gestureRH = '-'
			else:
				newOrder.gestureRH = data[o]['gestureRH'][0]

			if ('orderSpellLH' not in data[o]) or (int(data[o]['orderSpellLH']) not in validSpellIDs):
				newOrder.orderSpellLH = -1
			else:
				newOrder.orderSpellLH = int(data[o]['orderSpellRH'])

			if ('orderSpellRH' not in data[o]) or (int(data[o]['orderSpellRH']) not in validSpellIDs):
				newOrder.orderSpellRH = -1
			else:
				newOrder.orderSpellRH = int(data[o]['orderSpellRH'])

			if ('orderTargetLH' not in data[o]):
				newOrder.orderTargetLH = -1
			else:
				newOrder.orderTargetLH = int(data[o]['orderTargetLH'])

			if ('orderTargetRH' not in data[o]):
				newOrder.orderTargetRH = -1
			else:
				newOrder.orderTargetRH = int(data[o]['orderTargetRH'])

			if ('orderParalyzeHand' not in data[o]):
				newOrder.paralyzeHand = -1
			else:
				newOrder.paralyzeHand = int(data[o]['orderParalyzeHand'])

			if ('orderCharmHand' not in data[o]):
				newOrder.charmHand = -1
			else:
				newOrder.charmHand = int(data[o]['orderCharmHand'])

			if ('orderCastDelayedSpell' not in data[o]) or (int(data[o]['orderCastDelayedSpell']) not in [1]):
				newOrder.castDelayedSpell = 0
			else:
				newOrder.castDelayedSpell = int(data[o]['orderCastDelayedSpell'])

			if ('orderMakeSpellPermanent' not in data[o]) or (int(data[o]['orderMakeSpellPermanent']) not in [1,2]):
				newOrder.makeSpellPermanent = 0
			else:
				newOrder.makeSpellPermanent = int(data[o]['orderMakeSpellPermanent'])

			if ('commitSuicide' not in data[o]) or (int(data[o]['commitSuicide']) not in [1]):
				newOrder.commitSuicide = 0
			else:
				newOrder.commitSuicide = int(data[o]['commitSuicide'])

			if ('attackOrders' not in data[o]):
				newOrder.attackOrders = {}
			else:
				for i in data[o]['attackOrders']:
					if data[o]['attackOrders'][i] is not None:
						newOrder.attackOrders[int(i)] = int(data[o]['attackOrders'][i])

			self.orders.append(newOrder)

'''
matchID = 123456
turnNum = 1
validParticipantIDs = [1, 2]

validGestures = ['C','D','F','P','S','W','>','-']
validSpellIDs = range(1, 40)

print('Turn '+ str(turnNum) + 'has started. Expecting orders from participants: ' + ', '.join(map(str,validParticipantIDs)) + '.')

orders = Orders('match_orders.json')

data = orders.loadRawOrdersFromJSON()
orders.validateOrders(data, matchID, turnNum, validParticipantIDs, validGestures, validSpellIDs)

receivedOrders = []
missingOrders = []
for p in validParticipantIDs:
	check = orders.searchOrders(matchID, turnNum, p)
	if check:
		receivedOrders.append(p)
	else:
		missingOrders.append(p)

print('Found orders from participants: ' + ', '.join(map(str,receivedOrders)) + '.')

if len(missingOrders) == 0:
	print('All orders received, processing with casting spells for the turn.')
else:
	print('Missing orders from participants: ' + ', '.join(map(str,missingOrders)) + '.')
'''