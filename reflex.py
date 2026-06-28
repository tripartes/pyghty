import types
import inspect

typeAbbrevs = {
	type: "T",
	dict: "D",
	list: "L",
	int: "i",
	float: "f",
	complex: "c",
	object: "O",
}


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


def prSource(o):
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
		if type(at) == type({}):
			s = type(at)
		elif type(at) == type([]):
			s = type(at)
		elif type(at) == type(set()):
			s = type(at)
		elif type(at) == type("") and at.count("\n") > 0:
			s = type(at)
		else:
			s = at
		print(f"{ansiBold(i)}: {s}")


def prSubclasses(o):
	"""Pretty prints all subclasses of a given class."""
	for c in o.__subclasses__():
		if c == type:
			continue
		print(f"{c} {type(c)} {c.__name__} {len(c.__subclasses__())}")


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
	if sort:
		st = lst.copy()
		st.sort()
	else:
		st = lst
	for i in st:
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

