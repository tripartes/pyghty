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
	- sort() - sorts the contents using default sort order (tuple, asc)
	- print() - prints contents to the console
	- as_html() - renders the contents as an HTML string
	"""

	def __init__(self, rowtype, col_names, col_objects, root, contents_list = None):
		self.rowtype = rowtype
		self.col_names = col_names
		self.col_objects = col_objects
		self.root = root
		self.contents = [] if contents_list is None else contents_list

	def __len__(self):
		return len(self.contents)

	def __getitem__(self, i):
		return self.contents[i]

	def __iter__(self):
		return iter(self.contents)

	def sort(self):
		"""Sorts the contents."""

		self.contents.sort()
		return self

	def print(self):
		"""Print the contents to the console."""

		print("RowId ** " + " ** ".join(self.rowtype._fields))
		i = 0
		for ln in self.contents:
			print(f"{str(i)}: {' '.join(str(o) for o in ln)}")
			i += 1

	def as_html(self):
		"""Print the contents to an HTML string."""

		sb = HtmlStringBuilder()
		sb.simple_table(self.col_names, self.contents)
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

	def __init__(self, root, contents_text):
		self.root = root
		self.contents = contents_text

	def __len__(self):
		return len(self.contents)

	def __getitem__(self, i):
		return self.contents[i]

	def __iter__(self):
		return iter(self.contents)

	def __str__(self):
		return self.contents

	def print(self):
		"""Print the contents to the console."""

		print(self.contents)

	def as_html(self):
		"""Print the contents to an HTML string."""

		sb = HtmlStringBuilder()
		return sb.pre(html.escape(self.contents)).build('\n')
