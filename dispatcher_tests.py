import unittest

from dispatcher import *
import inspect

class TestBasicCommandDispatching(unittest.TestCase):
	def testDispatcherInit(self):
		d = Dispatcher(None,"")
		self.assertTrue(len(d.commands) > 0)
		self.assertTrue(inspect.ismethod(d.commands['h']))
		self.assertTrue(inspect.ismethod(d.commands['help']))
		self.assertTrue(d.commands['h'] == d.commands['help'])
		self.assertTrue(d.commands['pr'] == d.commands['print'])

	def testDispatcherDryRun(self):
		d = Dispatcher(object, '')
		d.enqueueCmd('')
		d.run()

	def testDispatcherNumbers(self):
		d = Dispatcher(object, '10')
		self.assertTrue(d.wrkStack == [10])
		d.enqueueCmd('20 30')
		d.run()
		self.assertTrue(d.wrkStack == [10, 20, 30])

	def testCmd_qsc(self):
		d = Dispatcher(object, 'qsc')

	def testCmd_rerunQueryWithNewCurrentObject(self):
		d = Dispatcher(object)
		d.enqueueCmd('qsc').run()
		newCurrentObject = d.lastQryResults[11].Class
		d.enqueueCmd('11 cur').run()
		self.assertTrue(d.currentObject == newCurrentObject)
		d.enqueueCmd('qsc').run()
		self.assertTrue(d.currentObject == newCurrentObject)
		self.assertTrue(d.lastQryResults.root == newCurrentObject)
		self.assertTrue(d.cmdQueue == [])
		self.assertTrue(d.wrkStack == [])

	def testCmd_rerunQueryWithNewCurrentObjectSingleCmd(self):
		d = Dispatcher(object)
		d.enqueueCmd('qsc 11 cur qsc').run()
		self.assertTrue(d.cmdQueue == [])
		self.assertTrue(d.wrkStack == [])

if __name__ == '__main__':
	unittest.main()
