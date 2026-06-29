import cmd

class cmdShell(cmd.Cmd):
	prompt = ""
	def prepPrompt(self,s):
		return f"({s}) > "
	def preloop(self):
		self.prompt = self.prepPrompt("")
	def precmd(self, line):
		self.prompt = self.prepPrompt(line)
		return line
	def complete_go(self, text, line, begidx, endidx):
		return [f"{text}west", f"{text} <{line}> <{begidx}> <{endidx}>"]
	def emptyline(self):
		pass
	def do_go(self, arg):
		"Run command."
		print(f"GO {arg}")
	def do_bye(self, arg):
		"Close the REPL"
		print("Bye!")
		return True


if __name__ == "__main__":
	cs = cmdShell()
	cs.cmdloop()

