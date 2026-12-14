class RandomizedSet:

    def __init__(self):
        self.vals = {} # val -> idx
        self.lst = []
        self.size = 0

    def insert(self, val: int) -> bool:
        if val in self.vals:
            return False
        self.vals[val] = self.size
        self.lst.append(val)
        self.size += 1
        return True

    def remove(self, val: int) -> bool:
        if val not in self.vals:
            return False
        
        idx = self.vals[val]
        last_val = self.lst[self.size - 1]

        # Swap in list
        self.lst[idx], self.lst[self.size - 1] = self.lst[self.size - 1], self.lst[idx]
        
        # Swap idx in dict
        self.vals[val], self.vals[last_val] = self.vals[last_val], self.vals[val]

        # Delete from both
        self.lst.pop()
        del self.vals[val]
        self.size -= 1
        return True

    def getRandom(self) -> int:
        return random.choice(self.lst)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()