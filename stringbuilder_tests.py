import unittest
from stringbuilder import StringBuilder


class Test_000StringBuilderDefaults(unittest.TestCase):
	def DefaultIsDontIgnoreEmpty(self):
		"""StringBuilder doesn't ignore empty input by default."""
		sb1 = StringBuilder()
		sb1.add()
		sb1.add()
		s1 = sb1.build('+++')
		sb2 = StringBuilder(ignoreEmpty = False)
		sb2.add()
		sb2.add()
		s2 = sb2.build('+++')
		self.assertTrue(len(s1) > 0)
		self.assertTrue(len(s2) > 0)
		self.assertEqual(s1, '+++')
		self.assertEqual(s2, '+++')
		self.assertEqual(len(s1), len(s2))

	def DefaultIsEmptyJoiner(self):
		"""StringBuilder doesn't ignore empty input by default."""
		sb1 = StringBuilder()
		sb1.add('Aaa')
		sb1.add('Bbb')
		s1 = sb1.build()
		sb2 = StringBuilder()
		sb2.add('Aaa')
		sb2.add('Bbb')
		s2 = sb2.build(joiner='')
		self.assertEqual(s1, 'AaaBbb')
		self.assertEqual(s2, 'AaaBbb')
		self.assertEqual(len(s1), len(s2))


class Test_00StringBuilderBasicDontIgnoreEmpty(unittest.TestCase):
	def test_00sEmptyInEmptyJoin(self):
		"""*** Don't ignore empty. Empty input, empty joiner."""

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

	def test_01EmptyInNonEmptyJoin(self):
		"""*** Don't ignore empty. Empty input, non-empty joiner."""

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


	def test_02NonEmptyInEmptyJoin(self):
		"""*** Don't ignore empty. Non-empty input, empty joiner."""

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

	def test_03NonEmptyInNonEmptyJoin(self):
		"""*** Don't ignore empty. Non-empty input, non-empty joiner."""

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


class Test_01StringBuilderBasicIgnoreEmpty(unittest.TestCase):
	"""StringBuilder class invariants"""

	def test_00EmptyInEmptyJoin(self):
		"""*** Ignore empty. Empty input, empty joiner."""

		sb = StringBuilder(ignoreEmpty = True)
		sb.add()
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add()
		sb.add()
		sb.add()
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('')
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('')
		sb.add('')
		sb.add('')
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add([])
		s = sb.build()
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add(['', '', ''])
		s = sb.build()
		self.assertEqual(s, '')

	def test_01EmptyInNonEmptyJoin(self):
		"""*** Ignore empty. Empty input, non-empty joiner."""

		sb = StringBuilder(ignoreEmpty = True)
		sb.add()
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add()
		sb.add()
		sb.add()
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('')
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('')
		sb.add('')
		sb.add('')
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add([])
		s = sb.build('*')
		self.assertEqual(s, '')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add(['', '', ''])
		s = sb.build('*')
		self.assertEqual(s, '')


	def test_02NonEmptyInEmptyJoin(self):
		"""*** Ignore empty. Non-empty input, empty joiner."""

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('stringbuilderclass')
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('string')
		sb.add('builder')
		sb.add('class')
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add(['stringbuilderclass'])
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add(['string', 'builder', 'class'])
		s = sb.build()
		self.assertEqual(s, 'stringbuilderclass')

	def test_03NonEmptyInNonEmptyJoin(self):
		"""*** Ignore empty. Non-empty input, non-empty joiner."""

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('stringbuilderclass')
		s = sb.build('*')
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add('string')
		sb.add('builder')
		sb.add('class')
		s = sb.build('*')
		self.assertEqual(s, 'string*builder*class')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add(['stringbuilderclass'])
		s = sb.build('*')
		self.assertEqual(s, 'stringbuilderclass')

		sb = StringBuilder(ignoreEmpty = True)
		sb.add(['string', 'builder', 'class'])
		s = sb.build('*')
		self.assertEqual(s, 'string*builder*class')

class Test_03StringBuilderLengthIgnoreEmpty(unittest.TestCase):
	"""StringBuilder class invariants"""

	def test_ManyShortStrings(self):
		"""*** Ignore empty. Empty input, empty joiner."""

		sb = StringBuilder(ignoreEmpty = True)
		for i in range(1000):
			sb.add('Aaa')
		s = sb.build()
		self.assertEqual(len(s), 1000*3)


if __name__ == '__main__':
	unittest.main()
