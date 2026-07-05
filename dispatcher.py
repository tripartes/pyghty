"""Command dispatcher class

Used to abstract the UI frontends.
"""

import inspect
import re

from reflex import *
from queries import *

class Dispatcher:
	"""Command dispatcher."""

	re_num = re.compile(r'^[0-9]+$')

	def alias(s):
		"""Add an alias that can be used to call the command in the REPL.

		The alias is stored in _alias attribute and is picked up when building the
		list of REPL commands.
		"""

		def _tagger(func):
			func._alias = s
			return func
		return _tagger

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

	def __init__(self, o = object):
		self.commands = {}
		self.cmdQueue = [] # stripped strings, one command per item
		self.wrkStack = [] # commands run on a simple stack machine
		self.currentObject = o
		self.lastQryResults = []
		self.buildCmdList()

	@alias("h")
	def do_help(self):
		"""Prints a summary of available commands."""

		prList(self.helpStr)
		return True

	@alias("pr")
	def do_print(self):
		"""Print query results to the console."""

		i = 0
		for r in (self.lastQryResults):
			print(f"{i}: {ansiBold(r[0])} {' '.join([str(i) for i in r[1:]])}")
			i += 1
		return True

	def do_fzf(self):
		"""Display query results in fzf."""

		fzf_in = "\n".join([ansiBold(r[0])+" "+" ".join([str(i) for i in r[1:]]) for r in self.lastQryResults])
		fzf(fzf_in,"--reverse","--ansi")
		return True

	@alias("cur")
	def do_makecurrent(self):
		"""Reads a number from the stack and makes the corresponding item the current object."""

		if len(self.wrkStack) == 0:
			print("ERR", "stack empty")
			return False
		i = self.wrkStack.pop(0)
		if type(i) != int:
			print("ERR", "expecting an int", i)
			return False
		if i < 0 or i >= len(self.lastQryResults):
			print("ERR", "index too large", i)
			return False
		self.currentObject = self.lastQryResults[i][1]
		return True

	@alias("qsc")
	def do_qrysubclasses(self):
		"""Finds direct subclasses of the current object."""

		self.lastQryResults = queries.qrySubclasses(self.currentObject)
		return True

	@alias("qasc")
	def do_qryallsubclasses(self):
		"""Finds all subclasses of the current object."""

		self.lastQryResults = queries.qryAllSubclasses(self.currentObject)
		return True

	@alias("q")
	def do_quit(self):
		return False


	def enqueueCmd(self, s):
		"""Add a new command line to the command queue."""
		self.cmdQueue.extend(s.split())

	def run(self):
		"""Run enqueued commands, one by one."""

		cont = True
		while cont and len(self.cmdQueue) > 0:
			cmd = self.cmdQueue.pop(0)
			if self.re_num.fullmatch(cmd) != None:
				self.wrkStack.append(int(cmd))
			else:
				cont = self.commands[cmd]()
		return cont


	def repl(self, obj = None, cmd = ""):
		"""Browsing REPL, uses Dispatcher to process the commands submitted by user."""

		if obj != None:
			self.currentObject = obj
		if cmd.strip() != "":
			self.enqueueCmd(cmd)
		try:
			cont = True
			cont = self.run() # process initial commands
			while cont:
				i = input(f"({self.currentObject.__name__}) > ")
				self.enqueueCmd(i)
				cont = self.run()
		except KeyboardInterrupt as e:
			print()
		return self
