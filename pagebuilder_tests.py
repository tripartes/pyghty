import unittest

from pagebuilder import PageBuilder


class Test_15HtmlStringBuilderTables(unittest.TestCase):
	def test_EmptyRow(self):
		pb = PageBuilder()
		pb.table_row([])
		s = pb.build()
		self.assertEqual(s, '')

if __name__ == '__main__':
	unittest.main()
