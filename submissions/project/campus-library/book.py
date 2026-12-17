class Book:
    # 1. __init__(self, title, author, copies=1): store all three on self
    # 2. borrow(self): take one copy and return True, or return False if none are left
    # 3. give_back(self): put one copy back
    # 4. describe(self): return "Title by Author (N available)"
    def __init__(self, title, author, copies=1):
        self.title = title
        self.author = author
        self._copies = copies
    def borrow(self):
        if self._copies > 0:
            self._copies = self._copies - 1
            return True
        return False
    def give_back(self):
        self._copies = self._copies + 1
    @property
    def available(self):
        return self._copies

    def describe(self):
        return self.title + " by " + self.author + " (" + str(self._copies) + " available)"

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))