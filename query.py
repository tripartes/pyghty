"""
Query results containers. Used to store query results and metadata about
their structure and how they were producted.

ResultsTable
ResultsText
"""

class ResultsTable:
	"""'Represents a table and the function ("query") that produced it.

	Should be used like an immutable list but can be refreshed using the
	run() method, possibly supplying a new root object for the query.

	Instance variables, table metadata
	- rowType - namedTuple type defining the row structure ("columns")
	- colName - column containing objects' display names
	- colsObjects - columns containing objects that can be used as roots for
		further queries

	Instance variables, table data
	- root - root object on which the query has been run (can be None)
	- results - list of rowType named tuples holding query results

	Instance methods
	- standard Iterable protocol (__len__(), __getitem__(), __iter__())
	- refresh() - reruns the associated query function
	"""

	def __init__(self, rowType, colNames, colObjects,
	root, resultsList):
		self.rowType = rowType
		self.colNames = colNames
		self.colObjects = colObjects
		self.root = root
		self.results = resultsList

	def __len__(self):
		return len(self.results)

	def __getitem__(self, i):
		return self.results[i]

	def __iter__(self):
		return iter(self.results)


class ResultsText:
	"""'Represents a multiline text and the query that produced it.

	Should be used like an immutable string but can be refreshed using the
	run() method, possibly supplying a new root object for the query.

	Instance variables, table metadata
	- rowType - namedTuple type defining the row structure ("columns")
	- colName - column containing objects' display names
	- colsObjects - columns containing objects that can be used as roots for
		further queries

	Instance variables, table data
	- root - root object on which the query has been run (can be None)
	- results - list of rowType named tuples holding query results

	Instance methods
	- standard Iterable protocol (__len__(), __getitem__(), __iter__())
	- refresh() - reruns the associated query function
	"""

	def __init__(self, rowType, colNames, colObjects,
	root, resultsText):
		self.root = root
		self.results = resultsText

	def __len__(self):
		return len(self.results)

	def __getitem__(self, i):
		return self.results[i]

	def __iter__(self):
		return iter(self.results)

	def __str__(self):
		return self.results
