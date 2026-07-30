import unittest
import numpy as np
from BloomFilter import CountingBloomFilter

class TestBloomFilter(unittest.TestCase):
    
    def setUp(self):
        self.test_configs = [
            {"n": 25000, "eps": 0.7, "name": "Config 1"},
            {"n": 130000, "eps": 0.15, "name": "Config 2"},
            {"n": 750000, "eps": 0.05, "name": "Config 3"}
        ]
        
        self.configs = []
        for cfg in self.test_configs:
            n = cfg["n"]
            eps = cfg["eps"]
            m = int(np.ceil(-n * np.log(eps) / (np.log(2) ** 2)))
            k = int(round((m / n) * np.log(2)))
            self.configs.append({
                "n": n, "eps": eps, "m": m, "k": k, "name": cfg["name"],
                "existing": [f"e_{i}" for i in range(n)],
                "non_existing": [f"n_{i}" for i in range(n, 2*n)]
            })
    
    def test_false_positive_rates(self):
        fill_levels = [0.25, 0.5, 0.75, 0.95]
        for cfg in self.configs:
            print(f"\n{cfg['name']}: n={cfg['n']}, eps={cfg['eps']}, m={cfg['m']}, k={cfg['k']}")
            for fill in fill_levels:
                bf = CountingBloomFilter(m=cfg["m"], k=cfg["k"])
                added = int(cfg["n"] * fill)
                for i in range(added):
                    bf.add(cfg["existing"][i])
                fp = 0
                for i in range(added):
                    if cfg["non_existing"][i] in bf:
                        fp += 1
                fp_rate = fp / added
                theoretical = (1 - np.exp(-cfg["k"] * added / cfg["m"])) ** cfg["k"]
                print(f"  {fill*100:.0f}%: measured={fp_rate:.6f}, theoretical={theoretical:.6f}")
    
    def test_union_operation(self):
        bf1 = CountingBloomFilter(m=1000, k=5)
        bf2 = CountingBloomFilter(m=1000, k=5)
        for i in range(100):
            bf1.add(f"A{i}")
        for i in range(50, 150):
            bf2.add(f"B{i}")
        bf1.add("common")
        bf2.add("common")
        bf_union = bf1 | bf2
        self.assertTrue("A0" in bf_union)
        self.assertTrue("B50" in bf_union)
        self.assertTrue("common" in bf_union)
        self.assertFalse("nonexistent" in bf_union)
    
    def test_intersection_operation(self):
        bf1 = CountingBloomFilter(m=1000, k=5)
        bf2 = CountingBloomFilter(m=1000, k=5)
        for i in range(100):
            bf1.add(f"elem_{i}")
        for i in range(50, 150):
            bf2.add(f"elem_{i}")
        bf1.add("shared")
        bf2.add("shared")
        bf_intersection = bf1 & bf2
        self.assertTrue("elem_50" in bf_intersection)
        self.assertTrue("shared" in bf_intersection)
        self.assertFalse("elem_0" in bf_intersection)
        self.assertFalse("elem_100" in bf_intersection)
    
if __name__ == "__main__":
    unittest.main()