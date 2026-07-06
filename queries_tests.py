import unittest
from queries import *

class TestAllQueriesRunOnBasicInput(unittest.TestCase):
	"""Try to run all the queries and check they returned something."""

	def test_QrySubclasses(self):
		q = QrySubclasses(object)
		self.assertTrue(len(q) > 0)

	def test_QryAllSubclasses(self):
		q = QryAllSubclasses(object)
		self.assertTrue(len(q) > 0)

	def test_QryGlobals(self):
		q = QryGlobals()
		self.assertTrue(len(q) > 0)

	def test_QryLoadedModules(self):
		q = QryLoadedModules()
		self.assertTrue(len(q) > 0)

	def test_QryDict(self):
		q = QryDict(vars(object))
		self.assertTrue(len(q) == len(vars(object)))

	def test_QryList(self):
		q = QryList(dir(object))
		self.assertTrue(len(q) == len(dir(object)))


class TestAllQueriesRunOnDegenerateInput(unittest.TestCase):
	"""Check if all queries handle None/empty input correctly."""

	def test_QrySubclasses(self):
		q = QrySubclasses(None)
		self.assertTrue(len(q) == 0)

	def test_QryAllSubclasses(self):
		q = QryAllSubclasses(None)
		self.assertTrue(len(q) == 0)

	def test_QryGlobals(self):
		q = QryGlobals(None)
		self.assertTrue(len(q) > 0)

	def test_QryLoadedModules(self):
		q = QryLoadedModules(None)
		self.assertTrue(len(q) > 0)

	def test_QryDict(self):
		q = QryDict({})
		self.assertTrue(len(q) == 0)

	def test_QryList(self):
		q = QryList([])
		self.assertTrue(len(q) == 0)


if __name__ == '__main__':
	unittest.main()
