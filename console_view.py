class ConsoleView:
    def show(self, msg):
        print(msg)

    def prompt(self, msg):
        return input(msg)

    def print_menu(self):
        print("""=== DNA/RNA MVC console ===
1) Input sequence
2) Validate
3) Transcribe DNA -> RNA
4) Reverse Transcribe RNA -> DNA
5) Reverse Complement
6) GC% & Length
7) Translate
8) Find ORFs
9) Mutate
0) Exit
""")
