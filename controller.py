from sequence_model import SequenceModel

class Controller:
    def __init__(self, view):
        self.view = view
        self.model = None

    def cmd_input_seq(self):
        seq = self.view.prompt("Enter sequence: ")
        self.model = SequenceModel(seq)
        self.view.show("Sequence updated.")

    def cmd_validate(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        self.view.show("Valid." if self.model.validate() else "Invalid!")

    def cmd_transcribe(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        self.model = self.model.transcribe()
        self.view.show("Transcribed.")

    def cmd_rev_transcribe(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        self.model = self.model.reverse_transcribe()
        self.view.show("Reverse-transcribed.")

    def cmd_rev_comp(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        self.model = self.model.complement()
        self.view.show("Reverse complement done.")

    def cmd_gc_len(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        self.view.show(f"GC%: {self.model.gc_content():.2f}")
        self.view.show(f"Length: {len(self.model.seq)}")

    def cmd_translate(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        aa = self.model.translate()
        self.view.show(f"AA: {aa}")

    def cmd_orfs(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        orfs = self.model.find_orfs()
        for st, end, ln in orfs:
            self.view.show(f"ORF {st}-{end} len={ln}")

    def cmd_mutate(self):
        if not self.model:
            self.view.show("No sequence.")
            return
        pos = int(self.view.prompt("Position: "))
        base = self.view.prompt("New base: ")
        self.model = self.model.mutate(pos, base)
        self.view.show("Mutated.")
