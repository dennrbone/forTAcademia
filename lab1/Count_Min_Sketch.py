import math
import cityhash

class CountMinSketch:

    def __init__(self, d = None, w = None, eps = None, delta = None):

        if eps is not None and delta is not None:
            self.w = math.ceil(math.e / eps)
            self.d = math.ceil(math.log(1 / delta))
        else:
            self.d = d
            self.w = w
        self.Cdw = [[0] * self.w for i in range(self.d)]
    
    def hash(self, item, i):
        return cityhash.CityHash64(f"{item}_{i}") % self.w
    
    def add(self, item, count = 1):
        for i in range(self.d):
            h = self.hash(item, i)
            self.Cdw[i][h] += count
    
    def estimate(self, item):
        return min(self.Cdw[i][self.hash(item, i)] for i in range(self.d))
    
    def __add__(self, other):
        assert self.d == other.d and self.w == other.w, "columns parameters do not match"
        new = CountMinSketch(d = self.d, w = self.w)
        for i in range(self.d):
            for j in range(self.w):
                new.Cdw[i][j] = self.Cdw[i][j] + other.Cdw[i][j]
        return new