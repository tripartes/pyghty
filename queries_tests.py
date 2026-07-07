import unittest
import queries

class TestAllQueriesRunOnBasicInput(unittest.TestCase):
	"""Try to run all the queries and check they returned something."""

	def test_QrySubclasses(self):
		q = queries.QrySubclasses(object)
		self.assertTrue(len(q) > 0)

	def test_QryAllSubclasses(self):
		q = queries.QryAllSubclasses(object)
		self.assertTrue(len(q) > 0)

	def test_QryGlobals(self):
		q = queries.QryGlobals()
		self.assertTrue(len(q) > 0)

	def test_QryLoadedModules(self):
		q = queries.QryLoadedModules()
		self.assertTrue(len(q) > 0)

	def test_QryInstanceAttrs(self):
		q = queries.QryInstanceAttrs(TabError)
		self.assertTrue(len(q) > 0)

	def test_QryMroAttrs(self):
		q = queries.QryMroAttrs(TabError)
		self.assertTrue(len(q) > 0)

	def test_QryDict(self):
		q = queries.QryDict(vars(object))
		self.assertTrue(len(q) == len(vars(object)))

	def test_QryList(self):
		q = queries.QryList(dir(object))
		self.assertTrue(len(q) == len(dir(object)))


class TestAllQueriesRunOnDegenerateInput(unittest.TestCase):
	"""Check if all queries handle None/empty input correctly."""

	def test_QrySubclasses(self):
		q = queries.QrySubclasses(None)
		self.assertTrue(len(q) == 0)

	def test_QryAllSubclasses(self):
		q = queries.QryAllSubclasses(None)
		self.assertTrue(len(q) == 0)

	def test_QryGlobals(self):
		q = queries.QryGlobals(None)
		self.assertTrue(len(q) > 0)

	def test_QryLoadedModules(self):
		q = queries.QryLoadedModules(None)
		self.assertTrue(len(q) > 0)

	def test_QryInstanceAttrs(self):
		q = queries.QryInstanceAttrs(None)
		self.assertEqual(len(q), 0)

	def test_QryMroAttrs(self):
		q = queries.QryMroAttrs(None)
		self.assertEqual(len(q), 0)
		q = queries.QryMroAttrs(object)
		self.assertEqual(len(q), len(vars(object)))

	def test_QryDict(self):
		q = queries.QryDict({})
		self.assertTrue(len(q) == 0)

	def test_QryList(self):
		q = queries.QryList([])
		self.assertTrue(len(q) == 0)


if __name__ == '__main__':
	unittest.main()
