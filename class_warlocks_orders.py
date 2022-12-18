import json


class WarlocksOrder:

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

		self.paralyzedHandID = -1
		self.charmHandID = -1

		self.delaySpell = 0,
		self.castDelayedSpell = 0,
		self.makeSpellPermanent = 0,
		self.commitSuicide = 0,
		
		self.paralyzeOrders = {}
		self.charmOrders = {}
		self.attackOrders = {}


class WarlocksOrders:

	def __init__(self):

		self.orders = []

	def loadOrdersFromFile(self, filename):

		data = None
		with open(filename, 'r') as f:
			data = json.load(f)
		return data

	def checkMissingOrders(self, matchID, currentTurn, validParticipantIDs):

		missingOrders = []
		for p in validParticipantIDs:
			order = self.searchOrders(matchID, currentTurn, p)
			if order is not None:
				pass
			else:
				missingOrders.append(p)	
		return missingOrders

	def searchOrders(self, matchID, turnNum, participantID):

		for order in self.orders:
			if ((order.matchID == matchID) 
					and (order.turnNum == turnNum)
					and (order.participantID == participantID)):
				return order
		return None

	def validateOrders(self, data, matchID, turnNum, handOffset, validParticipantIDs, validGestures, validSpellIDs):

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

			newOrder = WarlocksOrder()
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

			if ('delaySpell' not in data[o]):
				newOrder.delaySpell = 0
			else:
				newOrder.delaySpell = int(data[o]['delaySpell'])

			if ('castDelayedSpell' not in data[o]) or (int(data[o]['castDelayedSpell']) not in [1]):
				newOrder.castDelayedSpell = 0
			else:
				newOrder.castDelayedSpell = int(data[o]['castDelayedSpell'])

			if ('makeSpellPermanent' not in data[o]):
				newOrder.makeSpellPermanent = 0
			else:
				newOrder.makeSpellPermanent = int(data[o]['makeSpellPermanent'])

			if ('commitSuicide' not in data[o]) or (int(data[o]['commitSuicide']) not in [1]):
				newOrder.commitSuicide = 0
			else:
				newOrder.commitSuicide = int(data[o]['commitSuicide'])

			'''
			if ('paralyzedHandID' not in data[o]):
				newOrder.paralyzedHandID = -1
			else:
				newOrder.paralyzedHandID = int(data[o]['paralyzedHandID'])

			if ('charmHandID' not in data[o]):
				newOrder.charmHandID = -1
			else:
				newOrder.charmHandID = int(data[o]['charmHandID'])
			'''

			if ('paralyzeOrders' in data[o]):
				#newOrder.paralyzeOrders = {}
			#else:
				for i in data[o]['paralyzeOrders']:
					if data[o]['paralyzeOrders'][i] is not None:
						newOrder.paralyzeOrders[int(i) // handOffset] = int(i) #int(data[o]['paralyzeOrders'][i])

			if ('charmOrders' in data[o]):
				#newOrder.charmOrders = {}
			#else:
				for i in data[o]['charmOrders']:
					if data[o]['charmOrders'][i] is not None:
						newOrder.charmOrders[int(i) // handOffset] = (int(i), data[o]['charmOrders'][i])

			if ('attackOrders' in data[o]):
				#newOrder.attackOrders = {}
			#else:
				for i in data[o]['attackOrders']:
					if data[o]['attackOrders'][i] is not None:
						newOrder.attackOrders[int(i)] = int(data[o]['attackOrders'][i])

			self.orders.append(newOrder)
