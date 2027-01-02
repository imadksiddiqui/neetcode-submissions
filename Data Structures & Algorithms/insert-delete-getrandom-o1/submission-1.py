class RandomizedSet:

    def __init__(self):
        self.hashmap = {} #val, index in list
        self.indexlist = []
        self.size = 0
        

    def insert(self, val: int) -> bool:
        if val in self.hashmap:
            return False
        self.hashmap[val] = self.size
        self.indexlist.append(val)
        self.size += 1
        return True
        

    def remove(self, val: int) -> bool:
        if val not in self.hashmap:
            return False
        index = self.hashmap[val]
        self.indexlist[self.hashmap[val]], self.indexlist[-1] = self.indexlist[-1], self.indexlist[self.hashmap[val]]
        self.hashmap[self.indexlist[index]] = index
        del self.hashmap[val]
        self.indexlist.pop()
        self.size -= 1
        return True
        

    def getRandom(self) -> int:
        return random.choice(self.indexlist)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()