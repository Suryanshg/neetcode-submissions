class RandomizedSet:

    def __init__(self):
        self.idx_map = {} # Maps value to idx
        self.data = [] # Maps idx to value

    def insert(self, val: int) -> bool:
        if val not in self.idx_map:
            self.idx_map[val] = len(self.data)
            self.data.append(val)
            return True
        return False

    def remove(self, val: int) -> bool:
        if val in self.idx_map:
            idx = self.idx_map[val]
            last_idx = len(self.data) - 1
            last = self.data[last_idx]

            # Swap the val and last element in data in idx map and data
            self.idx_map[val], self.idx_map[last] = self.idx_map[last], self.idx_map[val]
            self.data[idx], self.data[last_idx] = self.data[last_idx], self.data[idx]

            # Remove the last element
            self.data.pop()
            del self.idx_map[val]

            return True
        return False

    def getRandom(self) -> int:
        return random.choice(self.data)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()