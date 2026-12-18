class HashTable:

    def __init__(self, initial_capacity=8):
        if initial_capacity < 4:
            initial_capacity = 4
        self.capacity = initial_capacity
        self.size = 0
        self.load_factor_threshold = 0.75
        self.buckets = [[] for _ in range(self.capacity)]

    def hash(self, key):
        hash_value = 0
        for char in str(key):
            hash_value = (hash_value * 31 + ord(char)) % self.capacity
        return hash_value

    def load_factor(self):
        return self.size / self.capacity

    def insert(self, key, value):
        if (self.size + 1) / self.capacity > self.load_factor_threshold:
            self._resize()

        index = self.hash(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.size += 1

    def search(self, key):
        index = self.hash(key)
        for k, v in self.buckets[index]:
            if k == key:
                return v
        return None

    def get(self, key):
        return self.search(key)

    def delete(self, key):
        index = self.hash(key)
        bucket = self.buckets[index]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.size -= 1
                return True
        return False

    def _resize(self):
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0

        for bucket in old_buckets:
            for key, value in bucket:
                self.insert(key, value)

    def __len__(self):
        return self.size
