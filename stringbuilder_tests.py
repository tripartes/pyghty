import unittest
from stringbuilder import StringBuilder


class TestStringBuilder(unittest.TestCase):
	"""StringBuilder class invariants"""

	def test_BasicTestsEmptyInEmptyJoin(self):
		"""Don't ignore empty. Empty input, empty joiner."""

		sb = StringBuilder()
		sb.add()
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add()
		sb.add()
		sb.add()
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add('')
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add('')
		sb.add('')
		sb.add('')
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add([])
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add(['', '', ''])
		s = sb.build()
		self.assertEqual(s, '')

	def test_BasicTestsEmptyInNonEmptyJoin(self):
		"""Don't ignore empty. Empty input, non-empty joiner."""

		sb = StringBuilder()
		sb.add()
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add()
		sb.add()
		sb.add()
		s = sb.build('*')
		self.assertEqual(s, '**')

		sb = StringBuilder()
		sb.add('')
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add('')
		sb.add('')
		sb.add('')
		s = sb.build('*')
		self.assertEqual(s, '**')

		sb = StringBuilder()
		sb.add([])
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder()
		sb.add(['', '', ''])
		s = sb.build('*')
		self.assertEqual(s, '**')


	def test_BasicTestsNonEmptyInEmptyJoin(self):
		"""Don't ignore empty. Non-empty input, empty joiner."""

		sb = StringBuilder()
		sb.add('stringbuilderclass')
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder()
		sb.add('string')
		sb.add('builder')
		sb.add('class')
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder()
		sb.add(['stringbuilderclass'])
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder()
		sb.add(['string', 'builder', 'class'])
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

	def test_BasicTestsNonEmptyInNonEmptyJoin(self):
		"""Don't ignore empty. Non-empty input, non-empty joiner."""

		sb = StringBuilder()
		sb.add('stringbuilderclass')
		s = sb.build('*')
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder()
		sb.add('string')
		sb.add('builder')
		sb.add('class')
		s = sb.build('*')
		self.assertEqual(s, 'string*builder*class')

		sb = StringBuilder()
		sb.add(['stringbuilderclass'])
		s = sb.build('*')
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder()
		sb.add(['string', 'builder', 'class'])
		s = sb.build('*')
		self.assertEqual(s, 'string*builder*class')


if __name__ == '__main__':
	unittest.main()
