"""REPL convenience tools

wlpaste()    - return a string pasted from the Wayland clipboard using wl-paste
wlcopy(s)    - copies a string to the Wayland clipboard using wl-copy
wlcopysrc(o) - like wlcopy() but for quick copying of method/function source code

doc(o)       - prints object's doc string
src(o)       - prints object's source code if available
"""

import subprocess
import inspect

# ==[ integration tools ]=================================================

def wlpaste():
	"""Returns system clipboard contents using wl-paste."""

	p = subprocess.run('wl-paste', capture_output=True, encoding='utf-8')
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")
		return p.returncode
	return p.stdout


def wlcopy(s):
	"""Saves s into the system clipboard using wl-copy."""

	p = subprocess.run('wl-copy', input=s, capture_output=False, encoding='utf-8')
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")
	return p.returncode


def wlcopysrc(o):
	"""Saves the source code of o into the system clipboard using wl-copy."""

	try:
		src = inspect.getsource(o)
	except TypeError as e:
		print(f"ERROR source not available: {e}")
		return -1
	p = subprocess.run(
		["sh","-c","unexpand --tab=4 | wl-copy"],
		input=src,capture_output=False,encoding='utf-8'
	)
	if p.returncode != 0:
		print()
		print(f"ERROR {p.returncode}")
	return p.returncode


# ==[ REPL convenience functions ]========================================

def doc(o):
	"""Prints object's docstring, if available."""

	try:
		print(o.__doc__)
	except AttributeError as e:
		print(f"(docstring not available: {e})")


def src(o):
	"""Prints object's source code, if available"""

	try:
		print(inspect.getsource(o))
	except TypeError as e:
		print(f"(source not available: {e})")
