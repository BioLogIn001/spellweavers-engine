class Actor:
	'''Base class for game actor (a participant or a monster).
	Contains data common to all actors.
	'''

	actorTypes = { 1: 'Player', 2: 'Monster' }

	def __init__(self, actorType, name, HP, maxHP):

		self.type = actorType
		self.name = name
		self.HP = HP
		self.maxHP = maxHP
		self.isAlive = 1

	def setIDs(self, ID):

		self.ID = ID

	def decreaseHP(self, diff):

		self.HP -= diff

	def increaseHP(self, diff):

		self.HP += diff
		if self.HP > self.maxHP:
			self.HP = self.maxHP

	def actorStatusReport(self):

		statusStr = 'Name: ' + self.name
		if self.isAlive == 0:
			statusStr += ' (DEAD)'
		statusStr += ', HP: ' + str(self.HP)
		for key in self.statuses:
			if self.statuses[key] > 0:
				if self.statuses[key] == 9999:
					strLength = 'permanent'
				else:
					strLength = str(self.statuses[key])
				statusStr += ', ' + key + ': ' + strLength
		return statusStr
