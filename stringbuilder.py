"""String builder classes (add string pieces together, then concatenate)

StringBuilder()  - basic string concatenator
RawHtmlBuilder() - provides standard HTML tags
HtmlBuilder()    - provides basic components like tables etc.
PageBuilder()    - provides app-specific page templates
"""


from __future__ import annotations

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
