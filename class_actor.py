class Actor:
	actorTypes = { 1: 'Player', 2: 'Monster' }
	def __init__(self,actorType,name,HP,maxHP):
		self.type=actorType
		self.name=name
		self.HP=HP
		self.maxHP=maxHP
		self.isAlive=1

	def actorStatusReport(self):
		statusStr='Name: '+self.name
		statusStr+=', HP: '+str(self.HP)
		for key in self.statuses:
			if self.statuses[key]>0:
				if self.statuses[key]==9999:
					strLength='permanent'
				else:
					strLength=str(self.statuses[key])
				statusStr+=', '+key+': '+strLength
		return statusStr
