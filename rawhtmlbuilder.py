from __future__ import annotations
from stringbuilder import StringBuilder


class RawHtmlBuilder(StringBuilder):
	"""Base class for building HTML pages. Provides standard HTML tags only."""

	def __init__(self) -> None:
		super().__init__(ignore_empty = True)
		self.open_tags = [] # stack of open tags

	def cur_nest_lvl(self) -> int:
		"""Returns how many tags are currently open."""
		return len(self.open_tags)

	def close_tags(self, lvl: int = -1) -> RawHtmlBuilder:
		"""Close up to <lvl> of tags, or all open tags if <lvl> is not specified."""

		tags_to_close = lvl if lvl >= 0 else len(self.open_tags)
		while len(self.open_tags) > 0 and tags_to_close > 0:
			self.add(self.open_tags.pop())
			tags_to_close -= 1
		return self

	def close_tags_upto(self, tag: str) -> RawHtmlBuilder:
		"""Close tags up to closest given tag (or close all if not found)."""

		match_tag = "</"+tag+">"
		while len(self.open_tags) > 0:
			t = self.open_tags.pop()
			self.add(t)
			if t == match_tag:
				break
		return self

	def finish(self) -> str:
		"""Closes all tags and returns the final concatenated string."""

		self.close_tags()
		return self.build('\n')

	def _pr_id(self, id: str | None = None) -> str:
		return '' if id is None else f" id='{id}'"
	def _pr_attribs(self, attrs: dict[str, str]) -> str:
		return ' '.join([f"{k}='{v}'" for k,v in attrs.items()])

	def tag(
		self, tag: str, id: str | None = None, contents:str | None = None,
		attrs: dict[str, str] | None = None
	) -> RawHtmlBuilder:
		"""Open a generic HTML tag.

		If <contents> is specified, the tag gets closed immediatelly.
		Otherwise, it has to be closed manually or by using a closeTags*() method.
		"""

		# TODO selfclosing tags (<tag />)
		if attrs is not None and len(attrs) > 0:
			self.add(f'<{tag}{self._pr_id(id)} {self._pr_attribs(attrs)}>')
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
	def html(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('html', id, contents, attrs)
	def header(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('header', id, contents, attrs)
	def title(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('title', id, contents, attrs)
	def body(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('body', id, contents, attrs)

	def a(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('a', id, contents, attrs)

	# body text tags
	def h1(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('h1', id, contents, attrs)
	def h2(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('h2', id, contents, attrs)
	def h3(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('h3', id, contents, attrs)
	def h4(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('h4', id, contents, attrs)
	def h5(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('h5', id, contents, attrs)
	def h6(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('h6', id, contents, attrs)
	def p(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('p', id, contents, attrs)
	def pre(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('pre', id, contents, attrs)

	# table tags
	def table(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('table', id, contents, attrs)
	def thead(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('thead', id, contents, attrs)
	def tbody(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('tbody', id, contents, attrs)
	def th(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('th', id, contents, attrs)
	def tr(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('tr', id, contents, attrs)
	def td(self, id: str | None = None, contents: str | None = None, attrs: dict[str, str] | None = None) -> RawHtmlBuilder:
		return self.tag('td', id, contents, attrs)
