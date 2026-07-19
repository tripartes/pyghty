"""String builder classes (add string pieces together, then build)

StringBuilder()
HtmlStringBuilder()
"""


from __future__ import annotations

class StringBuilder:
	"""Collects strings to be concatenated together later.

	Use .add(s) to add a string and .build()
	"""

	def __init__(self, ignoreEmpty: bool = False):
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

	def build(self, sep: str = ""):
		"""Returns a concatenation of accumulated strings with <sep> in between.

		Doesn't modify the original StringBuilder object or its contents.
		"""

		return sep.join(self.strList)

class HtmlStringBuilder(StringBuilder):
	def __init__(self):
		super().__init__(ignoreEmpty = True)
		self.openTags = [] # stack of open tags

	def curNestLvl(self):
		return len(self.openTags)

	def closeTags(self, lvl: int = -1):
		"""Close up to <lvl> of tags."""

		i = lvl if lvl >= 0 else len(self.openTags)
		while len(self.openTags) > 0 and i > 0:
			self.add(self.openTags.pop())
			i -= 1
		return self

	def closeTagsUpTo(self, tag: str):
		"""Close tags up to closest given tag (or close all if not found)."""

		matchTag = "</"+tag+">"
		while len(self.openTags) > 0:
			t = self.openTags.pop()
			self.add(t)
			if t == matchTag:
				break
		return self

	def tag(
		self, openTag: str, closeTag: str, contents:str | None = None,
		**kwargs
	) -> HtmlStringBuilder:
		self.add(openTag)
		self.add(contents)
		if contents is None:
			self.openTags.append(closeTag)
		else:
			self.add(closeTag)
		return self

	def html(self, contents: str | None = None, **kwargs) -> HtmlStringBuilder:
		return self.tag('<html>', '</html>', contents)

	def tableRow(self, row: list) -> HtmlStringBuilder:
		return self
