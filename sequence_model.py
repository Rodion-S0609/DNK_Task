class SequenceModel:
    def __init__(self, seq):
        self.seq = seq.upper()

    def validate(self):
        allowed = set("ATGCU")
        return all(c in allowed for c in self.seq)

    def gc_content(self):
        gc = sum(1 for c in self.seq if c in "GC")
        return (gc / len(self.seq)) * 100 if self.seq else 0

    def transcribe(self):
        return SequenceModel(self.seq.replace("T", "U"))

    def reverse_transcribe(self):
        return SequenceModel(self.seq.replace("U", "T"))

    def complement(self):
        comp_map = str.maketrans("ATGCU", "TACGA")
        return SequenceModel(self.seq.translate(comp_map)[::-1])

    def mutate(self, pos, new_base):
        seq_list = list(self.seq)
        seq_list[pos] = new_base.upper()
        return SequenceModel("".join(seq_list))

    def translate(self, frame=0, from_first_AUG=True):
        codon_table = {
            "AUG": "M","UUU": "F","UUC": "F","UUA": "L","UUG": "L",
            "UAA": "*","UAG": "*","UGA": "*"
        }
        rna = self.transcribe().seq
        start = 0
        if from_first_AUG:
            start = rna.find("AUG")
            if start == -1:
                return ""
        aa = []
        for i in range(start + frame, len(rna), 3):
            codon = rna[i:i+3]
            if len(codon) < 3:
                break
            aa_res = codon_table.get(codon, "?")
            if aa_res == "*":
                break
            aa.append(aa_res)
        return "".join(aa)

    def find_orfs(self, min_len=30):
        rna = self.transcribe().seq
        starts = [i for i in range(len(rna)) if rna.startswith("AUG", i)]
        orfs = []
        stop_codons = ["UAA", "UAG", "UGA"]
        for st in starts:
            for i in range(st, len(rna), 3):
                cod = rna[i:i+3]
                if cod in stop_codons:
                    length = i + 3 - st
                    if length >= min_len:
                        orfs.append((st, i+3, length))
                    break
        return orfs
