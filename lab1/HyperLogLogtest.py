import unittest
from HyperLogLog import HyperLogLog

class TestHyperLogLog(unittest.TestCase):
    def setUp(self):
        self.sizes = {'small': 18000, 'norm': 310000, 'big': 999999}
    
    def test_accuracy(self):
        print("ПУНКТ 5: Погрешность HyperLogLog на разных потоках")
        
        for name, size in self.sizes.items():
            h = HyperLogLog(eps=0.02)
            for i in range(size): 
                h.add(f"{i}")
            
            est = h.cardinality()
            abs_err = abs(est - size)
            rel_err = abs_err / size
            perc_err = rel_err * 100
            
            print(f"\n{name.upper()}: размер={size}")
            print(f"  Оценка: {est:.0f}")
            print(f"  Абсолютная ошибка: {abs_err:.0f}")
            print(f"  Относительная ошибка: {rel_err:.4f}")
            print(f"  Процентная ошибка: {perc_err:.2f}%")
    
    def test_union(self):
        print("ПУНКТ 6: Погрешность объединения small + norm")
        
        s = self.sizes['small']
        n = self.sizes['norm']
        
        h1 = HyperLogLog(eps=0.02)
        h2 = HyperLogLog(eps=0.02)
        
        for i in range(s): 
            h1.add(f"{i}")
        
        for i in range(s//2, n): 
            h2.add(f"{i}")
        
        hu = h1 + h2
        est = hu.cardinality()
        
        true_size = n  
        
        abs_err = abs(est - true_size)
        rel_err = abs_err / true_size
        perc_err = rel_err * 100
        
        print(f"\nsmall ({s}) + norm ({n})")
        print(f"  Истинный размер: {true_size}")
        print(f"  Оценка: {est:.0f}")
        print(f"  Абсолютная ошибка: {abs_err:.0f}")
        print(f"  Относительная ошибка: {rel_err:.4f}")
        print(f"  Процентная ошибка: {perc_err:.2f}%")

if __name__ == "__main__":
    unittest.main()