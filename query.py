"""
'Abstract' class representing a table and it's associated query.

Query - The base class defining the Query Protocol

saveResults() - A helper decorator that saves the results list into the query object.
"""

from functools import wraps

def saveResults(m):
	"""Decorator that saves method return value to self.results."""
	@wraps(m)
	def _wrapper(self, *args, **kwargs):
		ret = m(self, *args, **kwargs)
		self.results = ret
		return ret
	return _wrapper


class Query:
	"""'Abstract' class representing a table and it's associated query.

	Behaves like an immutable list to the outside but can be rerun using
	the run() method, possibly supplying a new root object for the query.
	Query results are cached indefinetelly in the 'results' instance variable.


	The Query Protocol

	Class variables
	- rowType - namedTuple type defining the row structure ("columns")
	- colName - column containing objects' display names
	- colsObjects - columns containing objects and can be used as roots for
		further queries

	Instance methods
	- standard Iterable protocol (__len__(), __getitem__(), __iter__())
	- run() - runs the query, called automatically in the constructor

	(A queries don't have to start from a root object, eg. globals, modules etc.)
	"""

	rowType = None
	colNames = None
	colsObjects = ()

	def __init__(self):
		self.root = None
		self.results = []

	def __len__(self):
		return len(self.results)

	def __getitem__(self, i):
		return self.results[i]

	def __iter__(self):
		return iter(self.results)

	def run(self, root):
		"Runs the query and stores the results as a list of self.rowType in self.results"

		self.results = []
		return self.results
