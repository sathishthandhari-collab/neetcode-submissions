class MyHashMap:

    def __init__(self):
        # self.data = [-1] * 1000001 
        self.size = 1000
        self.buckets = [[] for i in range(self.size)] 
    def _hash(self, key: int) -> int:
        return key % self.size

    def put(self, key: int, value: int) -> None:
        # self.data[key] = value
        idx = self._hash(key)
        for pair in self.buckets[idx]:
            if pair[0]==key:
                pair[1]= value
                return
        self.buckets[idx].append([key, value])

    def get(self, key: int) -> int:
        # return self.data[key]
        idx = self._hash(key)
        for pair in self.buckets[idx]:
            if pair[0] == key:
                return pair[1]
        return -1

    def remove(self, key: int) -> None:
        # self.data[key] = -1
        idx = self._hash(key)
        for i, pair in enumerate(self.buckets[idx]):
            if pair[0] == key:
                self.buckets[idx].pop(i)
                return


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)