class FreqStack:

    def __init__(self):
        self.freq = {}
        self.maxfreq = 0
        self.group = {}

    def push(self, val: int) -> None:
        if val not in self.freq:
            self.freq[val] = 0
        self.freq[val] += 1
        self.maxfreq = max(self.freq.values())
        if self.freq[val] not in self.group:
            self.group[self.freq[val]] = []
        self.group[self.freq[val]].append(val)


    def pop(self) -> int:
        val = self.group[self.maxfreq].pop()
        self.freq[val] -= 1
        if not self.group[self.maxfreq]:
            self.maxfreq -= 1
        return val
