import math
import numpy as np
import cityhash

class HyperLogLog:
    def __init__(self, p=None, eps=None):
        if eps is not None:
            self.p = math.ceil(2 * math.log2(1.04 / eps))
        else:
            self.p = p
        self.m = 1 << self.p
        self.registers = [0] * self.m
        
        if self.m == 16:
            self.alpha = 0.673
        elif self.m == 32:
            self.alpha = 0.697
        elif self.m == 64:
            self.alpha = 0.709
        else:
            self.alpha = 0.7213 / (1 + 1.079 / self.m)
    
    def hash(self, item):
        return cityhash.CityHash64(str(item))
    
    def add(self, item):
        h = self.hash(item)
        bucket = h >> (64 - self.p)
        rest = h & ((1 << (64 - self.p)) - 1)
        
        if rest == 0:
            zeros = 64 - self.p  
        else:
            zeros = (64 - self.p) - rest.bit_length()
        
        self.registers[bucket] = max(self.registers[bucket], zeros + 1)

    def cardinality(self):
        Z = 1 / sum([2.0 ** (-v) for v in self.registers])
        E = self.alpha * self.m * self.m * Z
        
        V = self.registers.count(0)
        if V > 0 and E < 2.5 * self.m:
            return self.m * math.log(self.m / V)

        if E > 2**30 and E < 2**32:
            return - (2**32) * math.log(1 - E / (2**32))
    
        return E

    def __add__(self, other):
        new = HyperLogLog(p=self.p)
        for i in range(len(self.registers)):
            new.registers[i] = max(self.registers[i], other.registers[i])
        return new

def date_generator():
    import datetime
    import random
    start = datetime.date(2000, 1, 1)
    while True:
        yield (start + datetime.timedelta(days=random.randint(0, 10000))).isoformat()