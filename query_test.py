import unittest
import query


class TestQueryCanBeCreated(unittest.TestCase):
	"""Just a basic check query.py "compiles\""""

	def test_QueryInit(self):
		q = query.Query()
		return self.assertEqual(len(q),0)

