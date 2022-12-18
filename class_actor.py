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
