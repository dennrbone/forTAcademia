import hashlib
import numpy as np


class HashFunction:

    def __init__(self):
        self.max_value = (1 << 30) - 1

    def hash_with_salt(self, item, salt):
        data_with_salt = f"{item}{salt}".encode("utf-8")
        hash_byte = hashlib.sha3_256(data_with_salt).digest()
        hash_int = int.from_bytes(hash_byte)
        return hash_int & self.max_value

class BloomFilter:

    def __init__(self, n=None, m=None, k=None, eps=None):
        if n is not None and eps is not None:
            self.m = int(np.ceil(-n * np.log(eps) / (np.log(2) ** 2)))
            self.k = int(round((self.m / n) * np.log(2)))
        else:
            self.m, self.k = m, k
        self.bits = [False] * self.m
        self.hash_func = HashFunction()

    def hashes(self, item):
        return [(self.hash_func.hash_with_salt(item,i) % self.m) for i in range(self.k)]
    
    def add(self, item):
        for i in self.hashes(item):
            self.bits[i] = True
    
    def __contains__(self,item):
        return sum(self.bits[i] == True for i in self.hashes(item)) == self.k
    
    def __or__(self, other):
        assert self.m == other.m and self.k == other.k, "The parameters do not match"
        new = BloomFilter(m=self.m, k=self.k)
        new.bits = [self.bits[i] or other.bits[i] for i in range(self.m)]
        return new

    def __and__(self, other):
        assert self.m == other.m and self.k == other.k, "The parameters do not match"
        new = BloomFilter(m=self.m, k=self.k)
        new.bits = [self.bits[i] and other.bits[i] for i in range(self.m)]
        return new


class CountingBloomFilter(BloomFilter):

    def __init__(self, m=None, k=None, n=None, eps=None):
        super().__init__(m, k, n, eps)
        self.counters = [0] * self.m
    
    def add(self, item):
        for i in self.hashes(item):
            self.counters[i] += 1
            
    def __contains__(self, item):
        return all(self.counters[i] > 0 for i in self.hashes(item))

    def remove(self, item):
        for i in self.hashes(item):
            self.counters[i] = max(0, self.counters[i] - 1)
    
    def __or__(self, other):
        assert self.m == other.m and self.k == other.k
        new = CountingBloomFilter(m=self.m, k=self.k)
        new.counters = [max(self.counters[i], other.counters[i]) for i in range(self.m)]
        return new

    def __and__(self, other):
        assert self.m == other.m and self.k == other.k
        new = CountingBloomFilter(m=self.m, k=self.k)
        new.counters = [min(self.counters[i], other.counters[i]) for i in range(self.m)]
        return new