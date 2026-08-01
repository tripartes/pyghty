"""Pre-made introspection queries.

QrySubclasses(root)
QryAllSubclasses(root)
QryGlobals()
QryLoadedModules()
QryInstanceAttrs(root)
OryMroAttrs(root)
QryDict(obj)
QryList(obj)
"""

from collections import namedtuple
from results import ResultsTable, ResultsText

from sys import modules
from inspect import getsource
from dis import dis


def rowtype(rtname, rtcolumns):
	"""Creates a new namedtuple and passes it to the function.

	The namedtuple is saved in rowtype attribute of the function object.
	"""

	rt = namedtuple(rtname, rtcolumns)
	def _rowtype(func):
		func.rowtype = rt
		return func
	return _rowtype


def getGlobalNamespace():
	"""Grabs the most global global namespace, ie. that of the __main__ module."""

	return vars(modules['__main__'])

class Query:
	def __init__():
		pass

class QrySubclasses(Query):
	"""Returns all direct subclasses of the root object."""

	rowType = namedtuple('RowSubclasses',
		("Name", "Class", "MetaClass", "DirSubQty"))
	colName = 0
	colsObjects = (1, 2)

	def __init__(self, root):
		super().__init__()
		self.run(root)

	def run(self, root):
		"""Returns all direct subclasses of the root object."""

		self.root = root
		if root is None:
			return []
		elif issubclass(root, type):
			subclasses = root.__subclasses__(root) # type.__subclasses__() needs an argument
		else:
			subclasses = root.__subclasses__()
		subclasses.sort(key = lambda c: c.__name__)
		ret = []
		for c in subclasses:
			if issubclass(c, type): # type.__subclasses__() needs an argument
				subQty = len(c.__subclasses__(c))
			else:
				subQty = len(c.__subclasses__())
			ret.append(
				self.rowType(c.__name__, c, type(c), subQty))
		return ret


class QryAllSubclasses(Query):
	"""Returns a recursivelly built list of all subclasses of given root object."""

	rowType = namedtuple('RowAllSubclasses',
		("Lvl", "Name", "Class", "MetaClass", "DirSubQty"))
	colName = 1
	colsObjects = (2, 3)

	def __init__(self, root):
		super().__init__()
		self.run(root)

	def run(self, root):
		"""Returns a recursivelly built list of all subclasses of given root object."""

		def _walk(root, lvl = 0):
			ret = []
			if root is None:
				return []
			elif issubclass(root, type):
				subclasses = root.__subclasses__(root) # type.__subclasses__() needs an argument
			else:
				subclasses = root.__subclasses__()
			for c in subclasses:
				if issubclass(c, type): # type.__subclasses__() needs an argument
					subs = c.__subclasses__(c)
				else:
					subs = c.__subclasses__()
				ret.append(self.rowType(lvl, c.__name__, c, type(c), len(subs)))
				if len(subs) > 0:
					ret.extend(_walk(c,lvl+1))
			return ret

		self.root = root
		return _walk(root,0)


class QryGlobals(Query):
	"""Returns all names present in THE global namespace."""

	rowType = namedtuple('RowGlobals',("Name", "Object", "Class"))
	colName = 0
	colsObjects = (1, 2)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	def run(self, root = None):
		"""Returns all names present in THE global namespace. Ignores root parameter."""

		root = getGlobalNamespace()
		self.root = root
		return [self.rowType(k, v, type(v)) for k, v in root.items()]


class _QryLoadedModules(Query):
	"""Returns all loaded modules as visible in sys.modules. Ignores root parameter."""

	rowType = namedtuple('RowModules',
		("ModuleName", "ModuleObject", "ModuleDictSize"))
	colName = 0
	colsObjects = (1,)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	def run(self, root = None):
		"""Returns all names present in THE global namespace."""

		root = modules
		self.root = root
		return [self.rowType(k, v, type(v)) for k, v in root.items()]


class QryInstanceAttrs(Query):
	"""Returns direct attributes for a given object."""

	rowType = namedtuple('RowAttributes',
		("AttribName", "AttribValue", "ValueClass", "AttribKind"))
	colName = 1
	colsObjects = (1,2,3,4)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	def run(self, root):
		"""Returns keys and values stored in a dictionary, including their classes."""

		self.root = root
		if hasattr(root,'__dict__'):
			return [self.rowType(k, v, type(v), "?")
				for k,v in vars(root).items()]
		else:
			return [] # no instance variables/attributes


class QryMroAttrs(Query):
	"""Returns attributes for a given object based on it's MRO."""

	rowType = namedtuple('RowAttributesMro',
		("Lvl", "ClassName", "Class", "AttribName",
		"AttribValue", "ValueClass", "AttribKind"))
	colName = 1
	colsObjects = (1,2,3,4)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	def run(self, root):
		"""Returns keys and values stored in a dictionary, including their classes."""

		self.root = root
		lvl = 0
		ret = []
		if hasattr(root, '__mro__'):
			mro = root.__mro__
		elif hasattr(root, '__bases__'):
			mro = root.__bases__
		elif hasattr(root, '__base__'):
			mro = [root.__base__]
		else:
			mro = []
		for i in mro:
			ret += sorted([(lvl, i, type(i), k, v, "?") for k, v in vars(i).items()])
			lvl += 1
		return ret


class QryDict(Query):
	"""Returns keys andvalues stored in a dictionary, including their classes."""

	rowType = namedtuple('RowDict',
		("Key", "KeyClass", "ValueObject", "ValueClass"))
	colName = None
	colsObjects = (1,2,3,4)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	def run(self, root):
		"""Returns keys andvalues stored in a dictionary, including their classes."""

		self.root = root
		return [self.rowType(k, type(k), v, type(v)) for k, v in root.items()]


class QryList(Query):
	"""Returns keys and values stored in a list, tuple etc., including their classes."""

	rowType = namedtuple('RowList',("Object", "Class"))
	colName = None
	colsObjects = (1,2)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	def run(self, root):
		"""Returns keys and values stored in a list, tuple etc., including their classes."""

		self.root = root
		return [self.rowType(i, type(i)) for i in root]


QryLoadedModulesRowType = namedtuple('RowModules',
	("ModuleName", "ModuleObject", "ModuleDictSize"))

@rowtype('RowModules', ("ModuleName", "ModuleObject", "ModuleDictSize"))
def qryLoadedModules():
	"""Returns all loaded modules as visible in sys.modules."""

	return ResultsTable(
		QryLoadedModulesRowType,
		("ModuleName", "ModuleObject", "ModuleDictSize"), (1,),
		modules,
		[QryLoadedModulesRowType(k, v, type(v)) for k, v in modules.items()]
	)

def qryDocString(o) -> str:
	"""Returns object's docstring, if available."""

	return ResultsText(
		o,
		o.__doc__
	)

def qrySourceCode(o) -> str:
	"""Returns object's source code, if available."""

	return ResultsText(
		o,
		getsource(o)
	)

def qryDisassembly(o) -> str:
	"""Returns object's disassembled bytecode as text, if available."""

	return ResultsText(
		o,
		dis(o)
	)
