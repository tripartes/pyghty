"""String builder classes (add string pieces together, then concatenate)

StringBuilder()
HtmlStringBuilder()
"""


from __future__ import annotations
import html

class StringBuilder:
	"""Collects strings to be concatenated together later.

	Use .add(s) to add a string and then .build() to concatenate all
	collected strings together.
	"""

	def __init__(self, ignore_empty: bool = False) -> None:
		self.ignore_empty = ignore_empty
		self.strings = []

	def add(self, s: str | list[str] = '') -> StringBuilder:
		"""Append a new string to the string builder."""

		if type(s) is list: # TODO iterable
			if self.ignore_empty:
				for i in s:
					if i != '':
						self.strings.append(i)
			else:
				self.strings.extend(s)
		else: # single value
			if self.ignore_empty and s == '':
				return self
			self.strings.append(s)
		return self

	def build(self, sep: str = "") -> StringBuilder:
		"""Returns a concatenation of accumulated strings with <sep> in between.

		Doesn't modify the original StringBuilder object or its contents.
		"""

		return sep.join(self.strings)


	def peek(self) -> str:
		"""Returns the latest added string, mostly for debugging and testing."""

		return self.strings[len(self.strings)-1] if len(self.strings) > 0 else ''

class HtmlStringBuilder(StringBuilder):
	def __init__(self) -> None:
		super().__init__(ignore_empty = True)
		self.open_tags = [] # stack of open tags

	def cur_nest_lvl(self) -> int:
		"""Returns how many tags are currently open."""
		return len(self.open_tags)

	def close_tags(self, lvl: int = -1) -> HtmlStringBuilder:
		"""Close up to <lvl> of tags, or all open tags if <lvl> is not specified."""

		tags_to_close = lvl if lvl >= 0 else len(self.open_tags)
		while len(self.open_tags) > 0 and tags_to_close > 0:
			self.add(self.open_tags.pop())
			tags_to_close -= 1
		return self

	def close_tags_upto(self, tag: str) -> HtmlStringBuilder:
		"""Close tags up to closest given tag (or close all if not found)."""

		match_tag = "</"+tag+">"
		while len(self.open_tags) > 0:
			t = self.open_tags.pop()
			self.add(t)
			if t == match_tag:
				break
		return self

	def _pr_id(self, id: str | None = None) -> str:
		return '' if id is None else f" id='{id}'"
	def _pr_attribs(self, attrs: dict[str, str]) -> str:
		return ' '.join([f"{k}='{v}'" for k,v in attrs.items()])

	def tag(
		self, tag: str, id: str | None = None, contents:str | None = None,
		attrs: dict[str, str] | None = None
	) -> HtmlStringBuilder:
		"""Open a generic HTML tag.

		If <contents> is specified, the tag gets closed immediatelly.
		Otherwise, it has to be closed manually or by using a closeTags*() method.
		"""

		# TODO selfclosing tags (<tag />)
		if attrs is not None and len(attrs) > 0:
			self.add(f'<{tag}{self._pr_id(id)}{self._pr_attribs(attrs)}>')
		else:
			self.add(f'<{tag}{self._pr_id(id)}>')
		if contents is None:
			self.open_tags.append('</'+tag+'>')
		else: # tags with contents get closed automatically
			self.add(contents)
			self.add('</'+tag+'>')
		return self

	# all below method have the same structure and would make much more
	# sense to generate them using metaprogramming but that would confuse
	# the hell out of any IDE and would break code completion

	# <contents> and attribute values are copied verbatim without escaping
	# so tags can be nested easily in wrapper functions/methods

	# basic tags
	def html(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('html', id, contents, attrs)
	def header(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('header', id, contents, attrs)
	def title(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('title', id, contents, attrs)
	def body(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('body', id, contents, attrs)

	# body text tags
	def h1(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('h1', id, contents, attrs)
	def h2(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('h2', id, contents, attrs)
	def h3(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('h3', id, contents, attrs)
	def h4(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('h4', id, contents, attrs)
	def h5(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('h5', id, contents, attrs)
	def h6(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('h6', id, contents, attrs)
	def p(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('p', id, contents, attrs)
	def pre(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('pre', id, contents, attrs)

	# table tags
	def table(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('table', id, contents, attrs)
	def thead(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('thead', id, contents, attrs)
	def tbody(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('tbody', id, contents, attrs)
	def th(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('th', id, contents, attrs)
	def tr(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('tr', id, contents, attrs)
	def td(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('td', id, contents, attrs)

	# convenience wrappers
	def table_header(self, headers: list[any]) -> HtmlStringBuilder:
		"""Builds a basic table header."""

		if len(headers) == 0:
			return self
		self.thead()
		# add the whole row as a single item so it could be printed
		# on a single line when building the final HTML output
		header_row = HtmlStringBuilder()
		for cell in headers:
			header_row.th(contents = html.escape(str(cell)))
		self.tr(contents=header_row.build())
		self.close_tags_upto('thead')
		return self

	def table_row(self, row: list[any]) -> HtmlStringBuilder:
		"""Builds a single table row out of a list of cell values."""

		if len(row) == 0:
			return self
		# add the whole row as a single item so it could be printed
		# on a single line when building the final HTML output
		row_cells = HtmlStringBuilder()
		for cell in row:
			row_cells.td(contents = html.escape(str(cell)))
		self.tr(contents=row_cells.build())
		return self

	def simple_table(self, headers, rows):
		"""Builds a simple table. Assumes headers and individual rows match in length."""

		self.table()
		self.table_header(headers)
		for row in rows:
			self.table_row(row)
		self.close_tags_upto('table')
		return self
