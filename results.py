"""
Query results containers. Used to store query results and metadata about
their structure and how they were producted.

ResultsTable
ResultsText
"""

from stringbuilder import HtmlStringBuilder
import html

class ResultsTable:
	"""Represents a table and the function ("query") that produced it.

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
	- print() - prints contents to the console
	- as_html() - renders the contents as an HTML string
	"""

	def __init__(self, rowtype, colNames, colObjects,
	root, resultsList):
		self.rowtype = rowtype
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

	def print(self):
		"""Print the contents to the console."""

		print("RowId ** " + " ** ".join(self.rowtype._fields))
		i = 0
		for ln in self.results:
			print(f"{str(i)}: {' '.join(str(o) for o in ln)}")
			i += 1

	def as_html(self):
		"""Print the contents to an HTML string."""

		sb = HtmlStringBuilder()
		sb.table()
		# sb.theader(self.colNames)
		# sb.close_tags_upto('theader')
		# sb.table_row()
		sb.tbody()
		for row in self.results:
			sb.table_row(row)
		sb.close_tags_upto('table')
		return sb.build('\n')

class ResultsText:
	"""Represents a multiline text and the query that produced it.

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
	- print() - prints contents to the console
	- as_html() - renders the contents as an HTML string
	"""

	def __init__(self, root, resultsText):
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

	def print(self):
		"""Print the contents to the console."""

		print(self.results)

	def as_html(self):
		"""Print the contents to an HTML string."""

		sb = HtmlStringBuilder()
		return sb.pre(html.escape(self.results)).build('\n')
