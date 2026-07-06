"""Pre-made introspection queries.

qrySubclasses(root)
qryAllSubclasses(root)
qryGlobals()
qryLoadedModules()
qryDict()
qryList()
"""

import inspect
from collections import namedtuple
from functools import wraps

def getGlobalNamespace():
	"""Grabs the most global global namespace, ie. that of the __main__ module."""

	from sys import modules as m
	return vars(m['__main__'])

def saveResults(m):
	"""Decorator that saves method return value to self.results."""
	@wraps(m)
	def _wrapper(self, *args, **kwargs):
		ret = m(self, *args, **kwargs)
		self.results = ret
		return ret
	return _wrapper


class Query:
	"""Abstract class representing a table and it's associated query.

	Behaves like an immutable list to the outside but can be rerun using
	the run() method, possibly supplying a new root object for the query.
	Query results are cached indefinetelly in the 'results' instance variable.

	All query objects should follow the same structure.

	Class members
	- rowType - namedTuple defining column names
	- colName - column containing objects' display names
	- colsObjects - columns containing objects and can be used as roots for
		further queries

	Instance members
	- run() - runs the query, called automatically in the constructor

	(The queries don't have to start from a root object, eg. globals, modules etc.)
	"""

	rowType = None
	colName = None
	colsObjects = ()

	def __init__(self):
		self.root = None
		self.results = []

	def __iter__(self):
		return iter(self.results)

	def __len__(self):
		return len(self.results)

	def __getitem__(self, i):
		return self.results[i]

	def run(self, root):
		self.results = []
		return self.results

class QrySubclasses(Query):
	"""Returns all direct subclasses of the root object."""

	rowType = namedtuple('RowSubclasses',("Name", "Class", "MetaClass", "DirSubQty"))
	colName = 0
	colsObjects = (1, 2)

	def __init__(self, root):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root):
		"""Returns all direct subclasses of the root object."""

		self.root = root
		if root == None:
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
			ret.append(self.rowType(c.__name__, c, type(c), subQty))
		return ret


class QryAllSubclasses(Query):
	"""Returns a recursivelly built list of all subclasses of given root object."""

	rowType = namedtuple('RowAllSubclasses',("Indent", "Name", "Class", "MetaClass", "DirSubQty"))
	colName = 1
	colsObjects = (2, 3)

	def __init__(self, root):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root):
		"""Returns a recursivelly built list of all subclasses of given root object."""

		def _walk(root, indent = 0):
			ret = []
			if root == None:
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
				ret.append(self.rowType(indent, c.__name__, c, type(c), len(subs)))
				if len(subs) > 0:
					ret.extend(_walk(c,indent+1))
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

	@saveResults
	def run(self, root = None):
		"""Returns all names present in THE global namespace. Ignores root parameter."""

		from sys import modules as m
		root = getGlobalNamespace()
		self.root = root
		return [self.rowType(k, v, type(v)) for k, v in root.items()]


class QryLoadedModules(Query):
	"""Returns all loaded modules as visible in sys.modules. Ignores root parameter."""

	rowType = namedtuple('RowModules',("ModuleName", "ModuleObject", "ModuleDictSize"))
	colName = 0
	colsObjects = (1)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root = None):
		"""Returns all names present in THE global namespace."""

		from sys import modules as m
		root = m
		self.root = root
		return [self.rowType(k, v, type(v)) for k, v in root.items()]


class QryDict(Query):
	"""Returns keys andvalues stored in a dictionary, including their classes."""

	rowType = namedtuple('RowDict',("Key", "KeyClass", "ValueObject", "ValueClass"))
	colName = None
	colsObjects = (1,2,3,4)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root):
		"""Returns keys andvalues stored in a dictionary, including their classes."""

		self.root = root
		return [self.rowType(k, type(k), v, type(v)) for k, v in root.items()]

class QryList(Query):
	"""Returns keys andvalues stored in a list, tuple etc., including their classes."""

	rowType = namedtuple('RowList',("Object", "Class"))
	colName = None
	colsObjects = (1,2)

	def __init__(self, root = None):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root):
		"""Returns keys andvalues stored in a list, tuple etc., including their classes."""

		self.root = root
		return [self.rowType(i, type(i)) for i in root]
