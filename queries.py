"""Pre-made introspection queries.

"""

import inspect
from collections import namedtuple
from functools import wraps

def saveResults(m):
	"""Decorator that saves method return value to self.results."""
	@wraps(m)
	def _wrapper(self, *args, **kwargs):
		ret = m(self, *args, **kwargs)
		self.results = ret
		return ret
	return _wrapper


class query:
	"""Abstract class representing a table and it's associated query.

	All query objects should follow the same structure.

	Class members
	- rowType - namedTuple defining column names
	- colName - column containing objects' display names
	- colsObjects - columns containing objects and can be used as roots for
		further queries

	Instance members
	- run() - runs the query, called automatically in the constructor
	- run(root) - runs the query, called automatically in the constructor

	(The queries don't have to start from a root object, eg. dir(), vars() etc.)
	"""

	rowType = None
	colName = None
	colsObjects = ()

	def __init__(self):
		self.results = []

	def run(self, root):
		self.results = []
		return self.results

class qrySubclasses(query):
	rowType = namedtuple('RowSubclasses',("Name", "Class", "MetaClass", "DirSubQty"))
	colName = 0
	colsObjects = (1, 2)

	def __init__(self, root):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root):
		"""All direct subclasses based on the root object."""

		if issubclass(root, type):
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


class qryAllSubclasses(query):
	rowType = namedtuple('RowAllSubclasses',("Indent", "Name", "Class", "MetaClass", "DirSubQty"))
	colName = 1
	colsObjects = (2, 3)

	def __init__(self, root):
		super().__init__()
		self.run(root)

	@saveResults
	def run(self, root):
		"""Recursively builds a list of all subclasses of given root object."""

		def _walk(root,indent = 0):
			ret = []
			if issubclass(root, type):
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

		return _walk(root,0)
