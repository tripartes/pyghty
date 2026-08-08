import unittest

from rawhtmlbuilder import RawHtmlBuilder


class Test_NestingLevels(unittest.TestCase):
	def test_EmptyNesting(self):
		rhb = RawHtmlBuilder()
		self.assertEqual(rhb.cur_nest_lvl(), 0)
		self.assertEqual(rhb.build(),'')
		self.assertEqual(rhb.finish(),'')

	def test_SimpleNesting(self):
		rhb = RawHtmlBuilder()
		rhb.tag('x')
		self.assertEqual(rhb.cur_nest_lvl(), 1)
		rhb.tag('y')
		self.assertEqual(rhb.cur_nest_lvl(), 2)
		rhb.tag('z')
		self.assertEqual(rhb.cur_nest_lvl(), 3)
		self.assertEqual(rhb.build(),'<x><y><z>')
		self.assertEqual(rhb.finish(),'<x>\n<y>\n<z>\n</z>\n</y>\n</x>')

	def test_OpenCloseNesting(self):
		rhb = RawHtmlBuilder()
		rhb.tag('x')
		rhb.tag('y')
		rhb.tag('z')
		rhb.close_tags(2)
		self.assertEqual(rhb.build(),'<x><y><z></z></y>')
		self.assertEqual(rhb.cur_nest_lvl(), 1)
		self.assertEqual(rhb.finish(),'<x>\n<y>\n<z>\n</z>\n</y>\n</x>')

	def test_CloseTagsUpto(self):
		rhb = RawHtmlBuilder()
		rhb.tag('one')
		rhb.tag('two')
		rhb.tag('three')
		rhb.tag('four')
		rhb.close_tags_upto('three')
		self.assertEqual(rhb.build(),'<one><two><three><four></four></three>')
		self.assertEqual(rhb.cur_nest_lvl(), 2)
		self.assertEqual(rhb.finish(),
			'<one>\n<two>\n<three>\n<four>\n</four>\n</three>\n</two>\n</one>'
		)

class Test_TagAttributes(unittest.TestCase):
	def test_IdIsEmpty(self):
		rhb = RawHtmlBuilder()
		rhb.tag('tag')
		self.assertEqual(rhb.build(),'<tag>')

	def test_IdIsNotEmpty(self):
		# assumes using single quotes for attributes
		rhb = RawHtmlBuilder()
		rhb.tag('tag', id='tagid')
		self.assertEqual(rhb.build(),"<tag id='tagid'>")


if __name__ == '__main__':
	unittest.main()
