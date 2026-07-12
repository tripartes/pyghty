"""Command dispatcher class

Used to abstract the UI frontends.
"""

import inspect
import re

import reflex

def alias(s):
	"""Add an alias that can be used to call the command in the REPL.

	The alias is stored in _alias attribute and is picked up when building the
	list of REPL commands.
	"""

	def _tagger(func):
		func._alias = s
		return func
	return _tagger

class Dispatcher:
	"""Command dispatcher."""

	re_num = re.compile(r'^[0-9]+$')

	def registerCommand(self, cmdName, cmdAlias, cmdFunc, cmdHelp = ''):
		# TODO change to regex ^[_A-Za-z][_A-Za-z0-9]*$
		_cmdName = cmdName.strip()
		if cmdName is None or _cmdName == '':
			raise TypeError('cmdName must be a non-empty string!', cmdName)
		if not callable(cmdFunc):
			raise TypeError('cmdFunc must be callable!', cmdFunc)
		if cmdAlias is not None and cmdAlias != '':
			self.commands[cmdAlias] = cmdFunc
		self.commands[_cmdName] = cmdFunc

		if cmdHelp != '':
			_cmdHelp = cmdHelp
		elif cmdFunc.__doc__ != '':
			_cmdHelp = cmdFunc.__doc__
		else:
			_cmdHelp = ''
		self.helpStr.append((cmdAlias, cmdName, _cmdHelp))
		return self

	def buildCmdList(self):
		self.commands = {}
		self.helpStr = []
		for a in dir(self):
			o = getattr(self, a)
			if inspect.ismethod(o) and a[:3] == "do_":
				cmdName = a[3:]
				if hasattr(o,'_alias'):
					cmdAlias = o._alias
					self.commands[o._alias] = o
				else:
					cmdAlias = ''
				self.helpStr.append((cmdAlias, cmdName, o.__doc__))
				self.commands[cmdName] = o
		return self

	def __init__(self, obj = object, cmd = ''):
		self.commands = {}
		self.cmdQueue = [] # stripped strings, one command per item
		self.wrkStack = [] # simple stack machine for running the commands
		self.buildCmdList()
		if cmd.strip() != '':
			self.enqueueCmd(cmd)
			self.run()

	@alias("!")
	def do_debugprint(self):
		"""Prints dispatcher's internal state."""
		print("QUEUE:", self.cmdQueue)
		print("STACK:", self.wrkStack)
		return True

	@alias("h")
	def do_help(self):
		"""Prints a summary of available commands."""

		reflex.prList(self.helpStr)
		return True

	@alias(".")
	def do_peek(self):
		"""Print the top stack element without popping it."""

		i = len(self.wrkStack)
		if i > 0:
			print(self.wrkStack[i - 1])
		return True

	def do_fzf(self):
		"""Display query results in fzf."""

		fzf_in = "\n".join([reflex.ansiBold(r[0])+" "+" ".join([str(i) for i in r[1:]]) for r in self.lastQuery])
		reflex.fzf(fzf_in,"--reverse","--ansi")
		return True

	def enqueueCmd(self, s):
		"""Add a command line to the queue. Commands prefixed with '!' are run immediatelly."""

		toqueue = s.split()
		runNow = []
		enqueue = []
		for c in toqueue:
			if c[:1] == "!" and c != "!":
				runNow.append(c)
			else:
				enqueue.append(c)
		for c in runNow:
			self.run()
		self.cmdQueue.extend(enqueue)
		return self

	def _executeCmd(self,s):
		"""Try to execute the string s representing a single command.

		This is when command strings are mapped to their corresponding methods.
		"""

		if self.re_num.fullmatch(s) is not None:
			self.wrkStack.append(int(s))
			return True
		else:
			try:
				return self.commands[s]()
			except KeyError as e:
				raise Exception('Unknown command','s',e)

	def step(self):
		"""Execute a single enqueued command."""

		# raises exception if queue is empty
		return self._executeCmd(self.cmdQueue.pop(0))

	def run(self):
		"""Execute all enqueued commands, one by one."""

		cont = True
		while cont and len(self.cmdQueue) > 0:
			cmd = self.cmdQueue.pop(0)
			cont = self._executeCmd(cmd)
		return cont

	def printPrompt(self):
		"""Default prompt for the REPL."""

		return f" [{len(self.wrkStack)}] > "

	def repl(self, initStack = None, initCmd = ""):
		"""A REPL to run registered commands manually."""

		if initStack is list:
			self.wrkStack.extend(initStack)
		if initCmd.strip() != "":
			self.enqueueCmd(initCmd)
		try:
			cont = True
			cont = self.run() # process initial commands
			while cont:
				i = input(self.printPrompt())
				self.enqueueCmd(i)
				try:
					cont = self.run()
				except Exception as e:
					print(e)
		except KeyboardInterrupt:
			print()
		return self
