import unittest

import inspect

import dispatcher


class TestBasicCommandDispatching(unittest.TestCase):
	"""
	All tests initialized with:
	d = dispatcher.Dispatcher(object, '')
	"""

	def test_DispatcherInit(self):
		d = dispatcher.Dispatcher(object, '')
		self.assertTrue(len(d.commands) > 0)
		self.assertTrue(inspect.ismethod(d.commands['h']))
		self.assertTrue(inspect.ismethod(d.commands['help']))
		self.assertEqual(d.commands['h'], d.commands['help'])
		self.assertEqual(d.commands['pr'], d.commands['print'])

	def test_DispatcherDryRun(self):
		d = dispatcher.Dispatcher(object, '')
		d.enqueueCmd('')
		d.run()
		self.assertIs(d.currentObject, object)
		self.assertIs(d.lastQuery.root, None)
		self.assertEqual(len(d.lastQuery), 0)
		self.assertEqual(d.cmdQueue, [])
		self.assertEqual(d.wrkStack, [])

	def test_DispatcherNumbers(self):
		d = dispatcher.Dispatcher(object, '')
		d.enqueueCmd('10')
		d.run()
		self.assertEqual(d.wrkStack, [10])
		d.enqueueCmd('20 30')
		d.run()
		self.assertEqual(d.wrkStack, [10, 20, 30])

	def test_Cmd_qsc(self):
		d = dispatcher.Dispatcher(object, '')
		d.enqueueCmd('qsc')
		d.run()
		self.assertIs(d.currentObject, object)
		self.assertIs(d.lastQuery.root, object)
		self.assertTrue(len(d.lastQuery) > 0)

	def test_Cmd_rerunQueryWithNewCurrentObject(self):
		d = dispatcher.Dispatcher(object)
		d.enqueueCmd('qsc').run()
		newCurrentObject = d.lastQuery[11].Class
		d.enqueueCmd('11 cur').run()
		self.assertEqual(d.currentObject, newCurrentObject)
		d.enqueueCmd('qsc').run()
		self.assertEqual(d.currentObject, newCurrentObject)
		self.assertEqual(d.lastQuery.root, newCurrentObject)
		self.assertEqual(d.cmdQueue, [])
		self.assertEqual(d.wrkStack, [])

	def test_Cmd_rerunQueryWithNewCurrentObjectSingleCmd(self):
		d = dispatcher.Dispatcher(object)
		d.enqueueCmd('qsc 11 cur qsc').run()
		self.assertEqual(d.cmdQueue, [])
		self.assertEqual(d.wrkStack, [])

	def test_Cmd_multipleQueriesWithDifferentRoots(self):
		d = dispatcher.Dispatcher(object)
		d.enqueueCmd('qsc').run()
		self.assertIs(d.currentObject, object)
		self.assertIs(d.lastQuery.root, object)
		self.assertTrue(len(d.lastQuery) > 0)
		self.assertEqual(d.cmdQueue, [])
		self.assertEqual(d.wrkStack, [])
		d.enqueueCmd('qasc').run()
		self.assertIs(d.currentObject, object)
		self.assertIs(d.lastQuery.root, object)
		self.assertTrue(len(d.lastQuery) > 0)
		self.assertEqual(d.cmdQueue, [])
		self.assertEqual(d.wrkStack, [])
		d.enqueueCmd('qg').run()
#		self.assertIsNot(d.currentObject, object)
		self.assertIsNot(d.lastQuery.root, object)
		self.assertTrue(len(d.lastQuery) > 0)
		self.assertEqual(d.cmdQueue, [])
		self.assertEqual(d.wrkStack, [])
		d.enqueueCmd('qlm').run()
#		self.assertIsNot(d.currentObject, object)
		self.assertTrue(d.lastQuery.root is not object)
		self.assertTrue(len(d.lastQuery) > 0)
		self.assertTrue(d.cmdQueue == [])
		self.assertTrue(d.wrkStack == [])


class TestDispatcherInitialization(unittest.TestCase):
	def test_NoParameters(self):
		d = dispatcher.Dispatcher()
		self.assertIs(d.currentObject, object)
		self.assertEqual(d.wrkStack, [])

	def test_Number(self):
		d = dispatcher.Dispatcher(cmd='10')
		self.assertIs(d.currentObject, object)
		self.assertEqual(d.wrkStack, [10])

	def test_Object_Numbers(self):
		d = dispatcher.Dispatcher(object, '10 20 30')
		self.assertIs(d.currentObject, object)
		self.assertEqual(d.wrkStack, [10, 20, 30])

	def test_Object_SingleCmd(self):
		d = dispatcher.Dispatcher(object, 'qsc')
		self.assertIs(d.currentObject, object)
		self.assertIs(d.lastQuery.root, object)
		self.assertTrue(len(d.lastQuery) > 0)


if __name__ == '__main__':
	unittest.main()
