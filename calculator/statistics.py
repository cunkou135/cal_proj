import math
from typing import Any, List, Union, Dict, Optional
from collections import Counter

class Statistics:
    def __init__(self):
        pass
    
    def mean(self, data: Union[List, tuple]) -> float:
        if not data:
            raise ValueError("Data is empty")
        return sum(data) / len(data)
    
    def median(self, data: Union[List, tuple]) -> float:
        if not data:
            raise ValueError("Data is empty")
        
        sorted_data = sorted(data)
        n = len(sorted_data)
        
        if n % 2 == 0:
            return (sorted_data[n//2 - 1] + sorted_data[n//2]) / 2
        return sorted_data[n//2]
    
    def mode(self, data: Union[List, tuple]) -> Union[Any, List[Any]]:
        if not data:
            raise ValueError("Data is empty")
        
        counter = Counter(data)
        max_count = max(counter.values())
        
        if max_count == 1:
            return []
        
        return [k for k, v in counter.items() if v == max_count]
    
    def harmonic_mean(self, data: Union[List, tuple]) -> float:
        if not data:
            raise ValueError("Data is empty")
        
        if any(x == 0 for x in data):
            raise ValueError("Harmonic mean undefined for zero values")
        
        return len(data) / sum(1/x for x in data)
    
    def geometric_mean(self, data: Union[List, tuple]) -> float:
        if not data:
            raise ValueError("Data is empty")
        
        if any(x <= 0 for x in data):
            raise ValueError("Geometric mean undefined for non-positive values")
        
        product = 1
        for x in data:
            product *= x
        
        return product ** (1/len(data))
    
    def variance(self, data: Union[List, tuple], population: bool = True) -> float:
        if not data:
            raise ValueError("Data is empty")
        
        mean = self.mean(data)
        n = len(data) if population else len(data) - 1
        
        if n <= 0:
            raise ValueError("Insufficient data points")
        
        return sum((x - mean) ** 2 for x in data) / n
    
    def std(self, data: Union[List, tuple], population: bool = True) -> float:
        return math.sqrt(self.variance(data, population))
    
    def covariance(self, x: Union[List, tuple], y: Union[List, tuple], population: bool = True) -> float:
        if len(x) != len(y):
            raise ValueError("Data sets must have the same length")
        
        if not x:
            raise ValueError("Data is empty")
        
        mean_x = self.mean(x)
        mean_y = self.mean(y)
        n = len(x) if population else len(x) - 1
        
        return sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(len(x))) / n
    
    def correlation(self, x: Union[List, tuple], y: Union[List, tuple]) -> float:
        if len(x) != len(y):
            raise ValueError("Data sets must have the same length")
        
        std_x = self.std(x)
        std_y = self.std(y)
        
        if std_x == 0 or std_y == 0:
            raise ValueError("Standard deviation is zero")
        
        return self.covariance(x, y) / (std_x * std_y)
    
    def percentile(self, data: Union[List, tuple], p: float) -> float:
        if not data:
            raise ValueError("Data is empty")
        
        if p < 0 or p > 100:
            raise ValueError("Percentile must be between 0 and 100")
        
        sorted_data = sorted(data)
        k = (len(sorted_data) - 1) * p / 100
        f = math.floor(k)
        c = math.ceil(k)
        
        if f == c:
            return sorted_data[int(k)]
        
        d0 = sorted_data[int(f)] * (c - k)
        d1 = sorted_data[int(c)] * (k - f)
        
        return d0 + d1
    
    def quartiles(self, data: Union[List, tuple]) -> Dict[str, float]:
        return {
            'Q1': self.percentile(data, 25),
            'Q2': self.percentile(data, 50),
            'Q3': self.percentile(data, 75),
        }
    
    def iqr(self, data: Union[List, tuple]) -> float:
        quartiles = self.quartiles(data)
        return quartiles['Q3'] - quartiles['Q1']
    
    def zscore(self, x: float, data: Union[List, tuple]) -> float:
        std = self.std(data)
        if std == 0:
            raise ValueError("Standard deviation is zero")
        return (x - self.mean(data)) / std
    
    def summary(self, data: Union[List, tuple]) -> Dict[str, Any]:
        if not data:
            raise ValueError("Data is empty")
        
        quartiles = self.quartiles(data)
        
        return {
            'count': len(data),
            'mean': self.mean(data),
            'median': self.median(data),
            'mode': self.mode(data),
            'std': self.std(data),
            'variance': self.variance(data),
            'min': min(data),
            'max': max(data),
            'range': max(data) - min(data),
            'Q1': quartiles['Q1'],
            'Q2': quartiles['Q2'],
            'Q3': quartiles['Q3'],
            'IQR': self.iqr(data),
            'harmonic_mean': self.harmonic_mean(data),
            'geometric_mean': self.geometric_mean(data),
        }
    
    def normalize(self, data: Union[List, tuple]) -> List[float]:
        if not data:
            raise ValueError("Data is empty")
        
        min_val = min(data)
        max_val = max(data)
        
        if max_val == min_val:
            return [0.5] * len(data)
        
        return [(x - min_val) / (max_val - min_val) for x in data]
    
    def standardize(self, data: Union[List, tuple]) -> List[float]:
        if not data:
            raise ValueError("Data is empty")
        
        mean = self.mean(data)
        std = self.std(data)
        
        if std == 0:
            raise ValueError("Standard deviation is zero")
        
        return [(x - mean) / std for x in data]
    
    def moving_average(self, data: Union[List, tuple], window: int) -> List[float]:
        if not data:
            raise ValueError("Data is empty")
        
        if window <= 0 or window > len(data):
            raise ValueError("Invalid window size")
        
        result = []
        for i in range(len(data) - window + 1):
            window_data = data[i:i + window]
            result.append(self.mean(window_data))
        
        return result
    
    def exponential_moving_average(self, data: Union[List, tuple], alpha: float = 0.3) -> List[float]:
        if not data:
            raise ValueError("Data is empty")
        
        if alpha <= 0 or alpha > 1:
            raise ValueError("Alpha must be between 0 and 1")
        
        result = [data[0]]
        for i in range(1, len(data)):
            ema = alpha * data[i] + (1 - alpha) * result[-1]
            result.append(ema)
        
        return result
    
    def linear_regression(self, x: Union[List, tuple], y: Union[List, tuple]) -> Dict[str, float]:
        if len(x) != len(y):
            raise ValueError("Data sets must have the same length")
        
        n = len(x)
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x[i] * y[i] for i in range(n))
        sum_x2 = sum(xi ** 2 for xi in x)
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
        intercept = (sum_y - slope * sum_x) / n
        
        return {
            'slope': slope,
            'intercept': intercept,
            'predict': lambda x: slope * x + intercept,
        }
