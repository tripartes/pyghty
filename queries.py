"""Pre-made introspection queries.

"""

import inspect
from collections import namedtuple

RowSubclasses = namedtuple('RowSubclasses',("Name","Class","MetaClass", "DirSubQty"))

def qrySubclasses(root):
	"""Returns a list of all direct subclasses of object o."""

	if issubclass(root, type):
		subclasses = root.__subclasses__(root) # type.__subclasses__() needs an argument
	else:
		subclasses = root.__subclasses__()
	subclasses.sort(key = lambda c: c.__name__)
	ret = []
	for c in subclasses:
		if issubclass(c, type): # type.__subclasses__() needs an argument
			subQty = len(c.__subclasses__(c))
		else:
			subQty = len(c.__subclasses__())
		ret.append(RowSubclasses(c.__name__, c, type(c), subQty))
	return ret

def qryAllSubclasses(root):
	"""Recursively builds a list of all subclasses of given root object."""
	def _walk(root,indent = 0):
		ret = []
		if issubclass(root, type):
			subclasses = root.__subclasses__(root) # type.__subclasses__() needs an argument
		else:
			subclasses = root.__subclasses__()
		for c in subclasses:
			ret.append((indent,c))
			if issubclass(c, type): # type.__subclasses__() needs an argument
				subs = c.__subclasses__(c)
			else:
				subs = c.__subclasses__()
			if len(subs) > 0:
				ret.extend(_walk(c,indent+1))
		return ret
	return _walk(root,0)
