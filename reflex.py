import types
import inspect
import subprocess

import queries

typeAbbrevs = {
	type: "T",
	dict: "D",
	list: "L",
	int: "i",
	float: "f",
	complex: "c",
	object: "O",
}


# ==[ integration tools ]=================================================
# should go to a separate file in the future

def wlpaste():
	"""Returns system clipboard contents using wl-paste."""

	p = subprocess.run('wl-paste', capture_output=True, encoding='utf-8')
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")
		return p.returncode
	return p.stdout


def wlcopy(s):
	"""Saves s into the system clipboard using wl-copy."""

	p = subprocess.run('wl-copy', input=s, capture_output=False, encoding='utf-8')
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")
	return p.returncode


def wlcopysrc(o):
	"""Saves the source code of o into the system clipboard using wl-copy."""

	try:
		src = inspect.getsource(o)
	except TypeError as e:
		print(f"ERROR source not available: {e}")
		return -1
	p = subprocess.run(
		["sh","-c","unexpand --tab=4 | wl-copy"],
		input=src,capture_output=False,encoding='utf-8'
	)
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")
	return p.returncode


def fzf(fzf_in,*fzf_args):
	"""Pipes contents of s to fzf and returns the selected item."""

	try:
		p = subprocess.run(["fzf",*fzf_args],input=fzf_in, capture_output=True, encoding='utf-8')
	except Exception as e:
		print(f"FAIL {e}")
		return -1
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")  # return 130 (SIGINT on Esc?
		return p.returncode
	return p.stdout


# ==[ terminal tools ]====================================================

def ansiBold(s):
	"""Wraps a string in ANSI \"bold\" escape sequences."""

	return f"\033[1m{(s)}\033[00m"


# ==[ REPL convenience functions ]========================================
# these work on arbitrary objects and simulate an object browser
# these print directly to the console using "print()"

def doc(o):
	"""Prints object's docstring, if available."""

	try:
		print(o.__doc__)
	except ArrtibuteError as e:
		print(f"(docstring not available: {e})")


def src(o):
	"""Prints object's source code, if available"""

	try:
		print(inspect.getsource(o))
	except TypeError as e:
		print(f"(source not available: {e})")


def prAttr(o):
	"""Rough sketch for an object inspector

	- for (some) container types, only the object type is printed instead of it's contents
	"""

	for i in dir(o):
		at = getattr(o,i)
		s = ""
		if isinstance(at, dict):
			s = type(at)
		elif isinstance(at, list):
			s = type(at)
		elif isinstance(at, set):
			s = type(at)
		elif isinstance(at, str) and at.count("\n") > 0:
			s = type(at)
		else:
			s = at
		print(f"{ansiBold(i)}: {s}")


def prSubclasses(o):
	"""Pretty prints all subclasses of a given class."""

	subclasses = o.__subclasses__()
	subclasses.sort(key = lambda c: c.__name__)
	for c in subclasses:
		if c == type:
			continue
		print(f"{ansiBold(c.__name__)} {c} {type(c)} {len(c.__subclasses__())}")


# == [ data formatting & pretty printing ] ===============================
# pretty printers for various containers, including specialized containers,
# like a list of object/class members returned from inspect.getmembers()

def prMemberList(mls: list):
	"""Pretty printing for inspect.getmembers() and inspect.getmembers_static()."""

	for i in mls:
		print(f"{ansiBold(i[0])} {i[1]}")


def prDict(d: dict):
	"""Pretty printing for dictionaries."""

	keys = list(d.keys())
	keys.sort()
	for k in keys:
		print(f"{ansiBold(k)}: {d[k]}")


def prList(lst, sort=False):
	"""Pretty printing for lists."""

	for i in sorted(lst, key = lambda c: c.__name__) if sort else lst:
		print(i)

def prNamedTupleList(lst, sort=False):
	"""Pretty printing for lists."""


	for i in sorted(lst, key = lambda c: c.__name__) if sort else lst:
		print(i)


# == [ junkyard ] ========================================================
# sketches, concept, etc.

def lensDict(d):
	"""Converts a dictionary into a list, suitable for being used as a menu."""

	i = 0
	ret = []
	for k in d:
		ret.append((f"{k}: {d[k]}", d[k]))
		i += 1
	return ret


def prWalkable(w):
	"""Pretty prints a list that can be used as menu with row ids."""

	i = 0
	for row in w:
		print(f"[{ansiBold(i)}] {row}")
		i += 1


def prIndent(lst):
	for i,c in lst:
		print(f"{" "*(4*i)}{c}")


def walkSubclasses(o):
	def _walk(o,indent = 0):
		ret = []
		s = type.__subclasses__(o)
		for c in s:
			print(f"{indent} {c}")
			ret.append((indent,c))
			subs = type.__subclasses__(c)
			if len(subs) > 0:
				ret.extend(_walk(c,indent+1))
		return ret
	return _walk(o,0)


# == [ menu building functions ] =========================================

def getSubclasses(o):
	"""Builds a list of all subclasses of a given object to be used as a menu."""

	subclasses = o.__subclasses__()
	subclasses.sort(key = lambda c: c.__name__)
	ret = [("Name","Class","MetaClass", "Subclasses")]
	for c in subclasses:
		if c == type: # type.__subclasses__() needs an argument
			continue  # there might be some more types which do this as well
		ret.append((c.__name__, c, type(c), len(c.__subclasses__())))
	return ret


def prSubclassesMenu(lst):
	h = lst[0]
	print(f"{ansiBold(h[0])} ** {ansiBold(h[1])} ** {ansiBold(h[2])} ** {ansiBold(h[3])}")
	for i, (name, c, mc, subs) in enumerate(lst[1:], start=1):
#		print(f"{i}: {ansiBold(row[0])} {row[1]} {row[2]} {row[3]}")
		print(f"{i}: {ansiBold(name)} {c} {mc} {subs}")

def prsub(lst):
	h = lst[0]
	outs = f"{ansiBold(h[0])} ** {ansiBold(h[1])} ** {ansiBold(h[2])} ** {ansiBold(h[3])}\n"
	for i, (name, c, mc, subs) in enumerate(lst[1:], start=1):
		outs += f"{i}: {ansiBold(name)} {c} {mc} {subs}\n"
	return outs


# == [ REPL infrastructure ] =============================================
# The final goal is to build some mc/fzf-like UI using Curses.
# The REPL serves as a testbed for all the browsing and inspecting logic
# and main UI/UX concepts before a Curses-based UI will be implementd.


def counter(start):
	"""Returns a counter function, """

	i = start
	def _counter():
		nonlocal i
		ret = i
		i += 1
		return ret
	return _counter # i


def inLoop(promptFunc = lambda : "> ",doFunc = print):
	"""Basic readline loop with prompt, passing the user-submitted line to doFunc()"""

	try:
		while True:
			i = input(promptFunc())
			doFunc(i)
	except KeyboardInterrupt as e:
		print()

def browse(o):
	"""Basic readline loop with prompt, passing the user-submitted line to doFunc()"""

	currentObject = o
	try:
		while True:
			scList = getSubclasses(currentObject)
			prSubclassesMenu(scList)
			i = input(f"({currentObject.__name__}) > ")
			i = i.strip().lower()
			if i == "q" or i == "quit" or i == "exit":
				break
			try:
				rowNo = int(i)
			except ValueError as e:
				print(f"Enter row number to browse the class. ({e})")
				continue
			if rowNo < 1 or rowNo > len(scList):
				print(f"Only {len(scList)} row(s) available.")
				continue
			currentObject = scList[rowNo][1]
	except KeyboardInterrupt as e:
		print()


class Dispatcher:
	"""Command dispatcher."""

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
				self.helpStr.append((o._alias, cmdName, o.__doc__))
				self.commands[o._alias] = o
				self.commands[cmdName] = o

	def __init__(self, o = None):
		self.currentObject = o
		self.commands = {}
		self.history = []
		self.nextCommand = []
		self.lastQryResults = []
		self.buildCmdList()

	def getCurrentObject(self):
		return self.currentObject

	def cmd(self, s):
		"""Add new command line to the command queue."""
		self.nextCommand.append(s)

	def run(self):
		while len(self.nextCommand) > 0:
			self.commands[self.nextCommand.pop(0)]()

	@alias("h")
	def do_help(self):
		"""Prints a summary of available commands."""

		prList(self.helpStr)

	@alias("pr")
	def do_print(self):
		"""Print query results to the console."""

		i = 0
		for r in (self.lastQryResults):
			print(f"{i}: {ansiBold(r[0])} {' '.join([str(i) for i in r[1:]])}")
			i += 1

	@alias("f")
	def do_fzf(self):
		"""Display query results in fzf."""

		fzf_in = "\n".join([ansiBold(r[0])+" "+" ".join([str(i) for i in r[1:]]) for r in d.lastQryResults])
		fzf(fzf_in,"--reverse","--ansi")

	@alias("qsc")
	def do_qrysubclasses(self):
		"""Finds direct subclasses of the current object."""

		self.lastQryResults = queries.qrySubclasses(self.currentObject)

	@alias("qasc")
	def do_qryallsubclasses(self):
		"""Finds all subclasses of the current object."""

		self.lastQryResults = queries.qryAllSubclasses(self.currentObject)

	@alias("q")
	def do_quit(self):
		print("QUIT (actually not)")


def browseRepl(o = object, cmd = "", dispatch = None):
	"""Browsing REPL, uses Dispatcher to process the commands submitted by user."""

	cmdDispatch = Dispatcher(o) if dispatch == None else dispatch
	cmdDispatch.cmd(cmd)
	try:
		while True:
			cmdDispatch.run()
			i = input(f"({cmdDispatch.getCurrentObject().__name__}) > ")
			i = i.strip().lower()
			if i == "q" or i == "quit" or i == "exit":
				break
			cmdDispatch.cmd(i)
	except KeyboardInterrupt as e:
		print()
	return dispatch
