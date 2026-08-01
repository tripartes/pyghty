import unittest
from stringbuilder import StringBuilder, HtmlStringBuilder


class Test_000StringBuilderDefaults(unittest.TestCase):
	def test_DefaultIgnoreEmptyIsFalse(self):
		"""StringBuilder doesn't ignore empty input by default."""

		sb = StringBuilder()
		sb.add()
		sb.add()
		s = sb.build('+++')
		self.assertEqual(s, '+++')

	def test_DefaultSepIsEmpty(self):
		"""StringBuilder joiner is empty by default."""

		sb = StringBuilder()
		sb.add('Aaa')
		sb.add('Bbb')
		s = sb.build()
		self.assertEqual(s, 'AaaBbb')


# helper functions

def sbAddOne(ignore_empty, sep, s):
	sb = StringBuilder(ignore_empty=ignore_empty)
	sb.add(s)
	return sb.build(sep=sep)

def sbAddThree(ignore_empty, sep, s1, s2, s3):
	sb = StringBuilder(ignore_empty=ignore_empty)
	sb.add(s1)
	sb.add(s2)
	sb.add(s3)
	return sb.build(sep=sep)

def sbAddList(ignore_empty, sep, slist):
	sb = StringBuilder(ignore_empty=ignore_empty)
	sb.add(slist)
	return sb.build(sep=sep)


class Test_00sbDontIgnoreEmpty(unittest.TestCase):
	def test_00DefaultParamIsEmpty(self):
		sb = StringBuilder(ignore_empty=False)
		sb.add()
		self.assertEqual(sb.build(sep='+++'), '')

	def test_AddThreeEmptyStringsEmptySep(self):
		self.assertEqual(sbAddThree(False,'','','',''), '')
	def test_AddThreeEmptyStringsNonEmptySep(self):
		self.assertEqual(sbAddThree(False,'+','','',''), '++')
	def test_AddEmptyNonEmptyMixEmptySep(self):
		self.assertEqual(sbAddThree(False,'','A','','B'), 'AB')
	def test_AddEmptyNonEmptyMixNonEmptySep(self):
		self.assertEqual(sbAddThree(False,'+','A','','B'), 'A++B')
	def test_AddNonEmptyEmptySep(self):
		self.assertEqual(sbAddThree(False,'','A','B','C'), 'ABC')
	def test_AddNonEmptyNonEmptySep(self):
		self.assertEqual(sbAddThree(False,'+','A','B','C'), 'A+B+C')

	def test_AddEmptyListEmptySep(self):
		self.assertEqual(sbAddList(False,'',[]), '')
	def test_AddEmptyListNonEmptySep(self):
		self.assertEqual(sbAddList(False,'+',[]), '')
	def test_AddListWithThreeEmptyStringsEmptySep(self):
		self.assertEqual(sbAddList(False,'',['','','']), '')
	def test_AddListWithThreeEmptyStringsNonEmptySep(self):
		self.assertEqual(sbAddList(False,'+',['','','']), '++')
	def test_AddListWithEmptyNonEmptyMixNonEmptySep(self):
		self.assertEqual(sbAddList(False,'+',['A','','B']), 'A++B')
	def test_AddListWithThreeNonEmptyStringsEmptySep(self):
		self.assertEqual(sbAddList(False,'',['A','B','C']), 'ABC')
	def test_AddListWithThreeNonEmptyStringsNonEmptySep(self):
		self.assertEqual(sbAddList(False,'+',['A','B','C']), 'A+B+C')

class Test_01sbIgnoreEmpty(unittest.TestCase):
	def test_AddThreeEmptyStringsEmptySep(self):
		self.assertEqual(sbAddThree(True,'','','',''), '')
	def test_AddThreeEmptyStringsNonEmptySep(self):
		self.assertEqual(sbAddThree(True,'+','','',''), '')
	def test_AddEmptyNonEmptyMixEmptySep(self):
		self.assertEqual(sbAddThree(True,'','A','','B'), 'AB')
	def test_AddEmptyNonEmptyMixNonEmptySep(self):
		self.assertEqual(sbAddThree(True,'+','A','','B'), 'A+B')
	def test_AddNonEmptyEmptySep(self):
		self.assertEqual(sbAddThree(True,'','A','B','C'), 'ABC')
	def test_AddNonEmptyNonEmptySep(self):
		self.assertEqual(sbAddThree(True,'+','A','B','C'), 'A+B+C')

	def test_AddListWithThreeEmptyStringsEmptySep(self):
		self.assertEqual(sbAddList(True,'',['','','']), '')
	def test_AddListWithThreeEmptyStringsNonEmptySep(self):
		self.assertEqual(sbAddList(True,'+',['','','']), '')
	def test_AddListWithEmptyNonEmptyMixNonEmptySep(self):
		self.assertEqual(sbAddList(True,'+',['A','','B']), 'A+B')
	def test_AddListWithThreeNonEmptyStringsEmptySep(self):
		self.assertEqual(sbAddList(True,'',['A','B','C']), 'ABC')
	def test_AddListWithThreeNonEmptyStringsNonEmptySep(self):
		self.assertEqual(sbAddList(True,'+',['A','B','C']), 'A+B+C')


class Test_10HtmlStringBuilderBasics(unittest.TestCase):
	def test_html(self):
		pass

class Test_15HtmlStringBuilderTables(unittest.TestCase):
	def test_EmptyRow(self):
		sb = HtmlStringBuilder()
		sb.table_row([])
		s = sb.build()
		self.assertEqual(s, '')

if __name__ == '__main__':
	unittest.main()
