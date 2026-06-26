def pr(lst):
	st = lst.copy()
	st.sort()
	for i in st:
		print(i)


def prSource(f):
	print(inspect.getsource(f))


def doc(o):
	print(o.__doc__)


def inLoop(promptFunc,doFunc):
	"""Basic readline loop with prompt, passing the user-submitted line to doFunc()"""
	try:
		while True:
			i = input(promptFunc())
			doFunc(i)
	except KeyboardInterrupt as e:
		print()


def prAttr(o):
	for i in dir(o):
		at = getattr(o,i)
		s = ""
		if type(at) == type({}):
			s = type(at)
		elif type(at) == type([]):
			s = type(at)
		elif type(at) == type(set()):
			s = type(at)
		elif type(at) == type("") and at.count("\n") > 0:
			s = type(at)
		else:
			s = at
		print(f"\033[1m{i}\033[00m: {s}")


def prDict(d: dict):
	keys = list(d.keys())
	keys.sort()
	for k in keys:
		print(f"\033[1m{k}\033[00m: {d[k]}")


def prList(ls: list):
	ls2 = ls.copy()
	ls2.sort()
	for i in ls2:
		print(i)


def prMemberList(mls: list):
	for i in mls:
		print(f"\033[1m{i[0]}\033[00m {i[1]}")
