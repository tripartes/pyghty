"""Pre-made introspection queries.

"""

import inspect
from collections import namedtuple

RowSubclasses = namedtuple('RowSubclasses',("Name","Class","MetaClass", "Subclasses"))

def qrySubclasses(o):
	"""Builds a list of all subclasses of a given object."""

	if issubclass(o, type):
		subclasses = type.__subclasses__(type) # type.__subclasses__() needs an argument
	else:
		subclasses = o.__subclasses__()
	subclasses.sort(key = lambda c: c.__name__)
	ret = []
	for c in subclasses:
		if issubclass(c, type): # type.__subclasses__() needs an argument
			subQty = len(c.__subclasses__(c))
		else:
			subQty = len(c.__subclasses__())
		ret.append(RowSubclasses(c.__name__, c, type(c), subQty))
	return ret
