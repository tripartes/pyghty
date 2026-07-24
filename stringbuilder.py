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

	def __init__(self, ignoreEmpty: bool = False) -> None:
		self.ignoreEmpty = ignoreEmpty
		self.strList = []

	def add(self, s: str | list[str] = '') -> StringBuilder:
		"""Append a new string to the string builder."""

		if type(s) is list: # TODO iterable
			if self.ignoreEmpty:
				for i in s:
					if i != '':
						self.strList.append(i)
			else:
				self.strList.extend(s)
		else: # single value
			if self.ignoreEmpty and s == '':
				return self
			self.strList.append(s)
		return self

	def build(self, sep: str = "") -> StringBuilder:
		"""Returns a concatenation of accumulated strings with <sep> in between.

		Doesn't modify the original StringBuilder object or its contents.
		"""

		return sep.join(self.strList)


	def peek(self) -> str:
		"""Returns the latest added string, mostly for debugging and testing."""

		return self.strList[len(self.strList)-1] if len(self.strList) > 0 else ''

class HtmlStringBuilder(StringBuilder):
	def __init__(self) -> None:
		super().__init__(ignoreEmpty = True)
		self.open_tags = [] # stack of open tags

	def curNestLvl(self) -> int:
		return len(self.open_tags)

	def close_tags(self, lvl: int = -1) -> HtmlStringBuilder:
		"""Close up to <lvl> of tags."""

		i = lvl if lvl >= 0 else len(self.open_tags)
		while len(self.open_tags) > 0 and i > 0:
			self.add(self.open_tags.pop())
			i -= 1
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
		return '' if id is None else f" id='{id}' "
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
	def theader(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('theader', id, contents, attrs)
	def tbody(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('tbody', id, contents, attrs)
	def tr(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('tr', id, contents, attrs)
	def td(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> HtmlStringBuilder:
		return self.tag('td', id, contents, attrs)

	# convenience wrappers
	def table_row(self, row: list[any]) -> HtmlStringBuilder:
		if len(row) == 0:
			return self
		# add the whole row as a single item so it could be printed
		# on a single line when building the final HTML output
		sb = HtmlStringBuilder()
		for cell in row:
			sb.td(contents = html.escape(str(cell)))
		self.tr(contents=sb.build())
		return self
