import unittest
import math
import random
from Count_Min_Sketch import CountMinSketch
from HyperLogLog import date_generator

class TestCountMinSketch(unittest.TestCase):
    
    def setUp(self):
        self.stream_sizes = {
            'norm': 310000,
            'big': 999999
        }
        self.eps = 0.01
        self.delta = 0.01
    
    def test_accuracy(self):
        print("\nПУНКТ 2: Оценка погрешности Count-Min Sketch")
        print("="*50)
        
        for name, size in self.stream_sizes.items():
            runs = 3
            all_errors = []
            
            for run in range(runs):
                cms = CountMinSketch(eps=self.eps, delta=self.delta)
                
                gen = date_generator()
                items = []
                for i in range(size):
                    item = next(gen)
                    items.append(item)
                    cms.add(item)
                
                errors = [cms.estimate(item) - 1 for item in items]
                avg_error = sum(errors) / len(errors)
                all_errors.append(avg_error)
            
            final_avg = sum(all_errors) / runs
            print(f"{name}: средняя ошибка = {final_avg:.4f} (по {runs} запускам)")
    
    def test_union_accuracy(self):
        print("\nПУНКТ 3: Оценка погрешности объединения")
        print("="*50)
        
        runs = 3
        errors = []
        
        for run in range(runs):
            cms1 = CountMinSketch(eps=self.eps, delta=self.delta)
            cms2 = CountMinSketch(eps=self.eps, delta=self.delta)
            
            size1, size2 = 100000, 150000
            
            for i in range(size1):
                cms1.add(f"x{i}")
            
            for i in range(size1//2, size2):
                cms2.add(f"x{i}")
            
            cms_union = cms1 + cms2
 
            
            err_sum = 0
            for idx in range(0,150000):
                item = f"x{idx}"
                est = cms_union.estimate(item)
                
                true = 0
                if idx < size1:
                    true += 1  
                if idx >= size1//2 and idx < size2:
                    true += 1  
                
                err_sum += est - true
            
            avg_error = err_sum / 150000
            errors.append(avg_error)
        final_avg = sum(errors) / runs
        print(f"Объединение: средняя ошибка = {final_avg:.4f} (по {runs} запускам)")
    
if __name__ == "__main__":
    unittest.main()