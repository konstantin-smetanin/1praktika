class HashMap:
    def __init__(self, size=10):
        self.size = size
        self._buckets = [[] for _ in range(size)]
        self._count = 0
    def _bucket_of(self, key):
        return self._buckets[hash(key) % self.size]
    def put(self, key, value):
        bucket = self._bucket_of(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._count += 1
    def get(self, key):
        bucket = self._bucket_of(key)
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)
    def remove(self, key):
        bucket = self._bucket_of(key)
        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                self._count -= 1
                return
        raise KeyError(key)
    def contains(self, key):
        bucket = self._bucket_of(key)
        for pair in bucket:
            if pair[0] == key:
                return True
        return False
    def __len__(self):
        return self._count
if __name__ == "__main__":
    m = HashMap()
    m.put("яблоко", 50)
    m.put("груша", 70)
    m.put("яблоко", 55)
    print(len(m))
    print(m.get("яблоко"))
    print(m.contains("слива"))
    m.remove("груша")
    try:
        print(m.get("груша"))
    except KeyError as e:
        print(e)
    m.put("пусто", None)
    print(m.contains("пусто"))
    print(m.get("пусто"))
    print(len(m))
