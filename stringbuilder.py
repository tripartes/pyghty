"""String builder classes (add string pieces together, then build)

StringBuilder()
HtmlStringBuilder()
"""

class StringBuilder:
	"""Collects strings to be concatenated together later."""

	def __init__(self, ignoreEmpty = False):
		self.ignoreEmpty = ignoreEmpty
		self.strList = []

	def add(self, s = ''):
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

	def build(self, joiner = ""):
		"""Returns all strings, concatenated together."""

		return joiner.join(self.strList)

