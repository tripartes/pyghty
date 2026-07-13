import unittest
import results


class TestResultsCanBeCreated(unittest.TestCase):
	"""Just a basic check results.py \"compiles\""""

	def test_ResultsTableInit(self):
		r = results.ResultsTable(None, (), (), None, [])
		return self.assertEqual(len(r),0)

	def test_ResultsTextInit(self):
		r = results.ResultsText(None, (), (), None, "")
		return self.assertEqual(len(r),0)

if __name__ == '__main__':
	unittest.main()
