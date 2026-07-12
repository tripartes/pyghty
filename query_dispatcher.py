"""Introspecion query commands for the dispatcher
"""

from dispatcher import Dispatcher, alias
import queries


class DispatcherInspect(Dispatcher):
	"""Command dispatcher."""

	def __init__(self, obj = object, cmd = ''):
		self.currentObject = obj
		self.lastQuery = queries.Query()
		super().__init__()


	@alias("cur")
	def do_makecurrent(self):
		"""Reads a number from the stack and makes the corresponding item the current object."""

		if len(self.wrkStack) == 0:
			print("ERR", "stack empty")
			return False
		i = self.wrkStack.pop()
		if type(i) is not int:
			print("ERR", "expecting an int", i)
			return False
		if i < 0 or i >= len(self.lastQuery):
			print("ERR", "index too large", i)
			return False
		self.currentObject = self.lastQuery[i][1]
		return True

	@alias("qsc")
	def do_qrysubclasses(self):
		"""Finds direct subclasses of the current object."""

		self.lastQuery = queries.QrySubclasses(self.currentObject)
		return True

	@alias("qasc")
	def do_qryallsubclasses(self):
		"""Finds all subclasses of the current object."""

		self.lastQuery = queries.QryAllSubclasses(self.currentObject)
		return True

	@alias("qg")
	def do_qryglobals(self):
		"""Finds all objects directly accessible in the global namespace."""

		self.lastQuery = queries.QryGlobals(self.currentObject)
		return True

	@alias("qlm")
	def do_qryloadedmodules(self):
		"""Finds all objects directly accessible in the global namespace."""

		self.lastQuery = queries.QryLoadedModules(self.currentObject)
		return True

	@alias("qd")
	def do_qrydict(self):
		"""Finds all keys and values of a dictionary."""

		self.lastQuery = queries.QryDict(self.currentObject)
		return True

	@alias("ql")
	def do_qrylist(self):
		"""Finds all values stored in an iterable like a list or a tuple."""

		self.lastQuery = queries.QryDict(self.currentObject)
		return True
