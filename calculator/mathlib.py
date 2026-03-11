import math
import cmath
import random
from typing import Any, Callable, Dict, List, Union

class MathLib:
    def __init__(self):
        self.functions: Dict[str, Callable[..., Any]] = {
            'sin': self._sin,
            'cos': self._cos,
            'tan': self._tan,
            'asin': self._asin,
            'acos': self._acos,
            'atan': self._atan,
            'atan2': self._atan2,
            'sinh': self._sinh,
            'cosh': self._cosh,
            'tanh': self._tanh,
            'sqrt': self._sqrt,
            'cbrt': self._cbrt,
            'abs': self._abs,
            'ln': self._ln,
            'log': self._log,
            'log10': self._log10,
            'log2': self._log2,
            'exp': self._exp,
            'fact': self._fact,
            'factorial': self._fact,
            'gcd': self._gcd,
            'lcm': self._lcm,
            'pow': self._pow,
            'mod': self._mod,
            'floor': self._floor,
            'ceil': self._ceil,
            'round': self._round,
            'min': self._min,
            'max': self._max,
            'sum': self._sum,
            'avg': self._avg,
            'mean': self._mean,
            'median': self._median,
            'std': self._std,
            'variance': self._variance,
            'range': self._range,
            'deg': self._deg,
            'rad': self._rad,
            'rand': self._rand,
            'randint': self._randint,
            'hypot': self._hypot,
            'dist': self._dist,
            'sign': self._sign,
            'clip': self._clip,
            'perm': self._perm,
            'comb': self._comb,
            'fib': self._fib,
            'prime': self._is_prime,
            'isprime': self._is_prime,
            'nextprime': self._next_prime,
            'prevprime': self._prev_prime,
            'primes': self._primes,
            'divisors': self._divisors,
            'digit_sum': self._digit_sum,
            'rev': self._reverse,
            'palindrome': self._is_palindrome,
        }
    
    def _sin(self, x: Any, deg: bool = False) -> Union[float, complex]:
        x = float(x)
        if deg:
            x = math.radians(x)
        return math.sin(x)
    
    def _cos(self, x: Any, deg: bool = False) -> Union[float, complex]:
        x = float(x)
        if deg:
            x = math.radians(x)
        return math.cos(x)
    
    def _tan(self, x: Any, deg: bool = False) -> Union[float, complex]:
        x = float(x)
        if deg:
            x = math.radians(x)
        return math.tan(x)
    
    def _asin(self, x: Any, deg: bool = False) -> Union[float, complex]:
        x = float(x)
        result = math.asin(x)
        if deg:
            result = math.degrees(result)
        return result
    
    def _acos(self, x: Any, deg: bool = False) -> Union[float, complex]:
        x = float(x)
        result = math.acos(x)
        if deg:
            result = math.degrees(result)
        return result
    
    def _atan(self, x: Any, deg: bool = False) -> Union[float, complex]:
        x = float(x)
        result = math.atan(x)
        if deg:
            result = math.degrees(result)
        return result
    
    def _atan2(self, y: Any, x: Any, deg: bool = False) -> Union[float, complex]:
        y, x = float(y), float(x)
        result = math.atan2(y, x)
        if deg:
            result = math.degrees(result)
        return result
    
    def _sinh(self, x: Any) -> float:
        return math.sinh(float(x))
    
    def _cosh(self, x: Any) -> float:
        return math.cosh(float(x))
    
    def _tanh(self, x: Any) -> float:
        return math.tanh(float(x))
    
    def _sqrt(self, x: Any) -> Union[float, complex]:
        x = float(x)
        if x < 0:
            return cmath.sqrt(x)
        return math.sqrt(x)
    
    def _cbrt(self, x: Any) -> float:
        x = float(x)
        if x < 0:
            return -math.pow(-x, 1/3)
        return math.pow(x, 1/3)
    
    def _abs(self, x: Any) -> Union[int, float]:
        if isinstance(x, complex):
            return abs(x)
        return abs(float(x))
    
    def _ln(self, x: Any) -> float:
        return math.log(float(x))
    
    def _log(self, x: Any, base: Any = None) -> float:
        x = float(x)
        if base is None:
            return math.log(x)
        return math.log(x, float(base))
    
    def _log10(self, x: Any) -> float:
        return math.log10(float(x))
    
    def _log2(self, x: Any) -> float:
        return math.log2(float(x))
    
    def _exp(self, x: Any) -> float:
        return math.exp(float(x))
    
    def _fact(self, n: Any) -> int:
        n = int(n)
        if n < 0:
            raise ValueError("Factorial undefined for negative numbers")
        if n > 999:
            raise ValueError("Number too large for factorial")
        return math.factorial(n)
    
    def _gcd(self, *args: Any) -> int:
        if len(args) < 2:
            raise ValueError("gcd requires at least 2 arguments")
        result = math.gcd(int(args[0]), int(args[1]))
        for arg in args[2:]:
            result = math.gcd(result, int(arg))
        return result
    
    def _lcm(self, *args: Any) -> int:
        if len(args) < 2:
            raise ValueError("lcm requires at least 2 arguments")
        result = abs(args[0] * args[1]) // math.gcd(args[0], args[1])
        for arg in args[2:]:
            result = abs(result * arg) // math.gcd(result, arg)
        return result
    
    def _pow(self, base: Any, exp: Any) -> float:
        return float(base) ** float(exp)
    
    def _mod(self, a: Any, b: Any) -> float:
        return float(a) % float(b)
    
    def _floor(self, x: Any) -> int:
        return math.floor(float(x))
    
    def _ceil(self, x: Any) -> int:
        return math.ceil(float(x))
    
    def _round(self, x: Any, ndigits: Any = 0) -> Union[int, float]:
        if ndigits is None:
            ndigits = 0
        return round(float(x), int(ndigits))
    
    def _min(self, *args: Any) -> Union[int, float]:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        return min(args)
    
    def _max(self, *args: Any) -> Union[int, float]:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        return max(args)
    
    def _sum(self, *args: Any) -> Union[int, float]:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        return sum(args)
    
    def _avg(self, *args: Any) -> Union[int, float]:
        return self._mean(*args)
    
    def _mean(self, *args: Any) -> Union[int, float]:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        return sum(args) / len(args)
    
    def _median(self, *args: Any) -> Union[int, float]:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        sorted_args = sorted(args)
        n = len(sorted_args)
        if n % 2 == 0:
            return (sorted_args[n//2 - 1] + sorted_args[n//2]) / 2
        return sorted_args[n//2]
    
    def _std(self, *args: Any) -> float:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        mean = sum(args) / len(args)
        variance = sum((x - mean) ** 2 for x in args) / len(args)
        return math.sqrt(variance)
    
    def _variance(self, *args: Any) -> float:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        mean = sum(args) / len(args)
        return sum((x - mean) ** 2 for x in args) / len(args)
    
    def _range(self, *args: Any) -> Union[int, float]:
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        return max(args) - min(args)
    
    def _deg(self, x: Any) -> float:
        return math.degrees(float(x))
    
    def _rad(self, x: Any) -> float:
        return math.radians(float(x))
    
    def _rand(self) -> float:
        return random.random()
    
    def _randint(self, a: Any, b: Any) -> int:
        return random.randint(int(a), int(b))
    
    def _hypot(self, *args: Any) -> float:
        return math.hypot(*[float(x) for x in args])
    
    def _dist(self, x1: Any, y1: Any, x2: Any = 0, y2: Any = 0) -> float:
        return math.sqrt((float(x2) - float(x1))**2 + (float(y2) - float(y1))**2)
    
    def _sign(self, x: Any) -> int:
        x = float(x)
        if x > 0:
            return 1
        elif x < 0:
            return -1
        return 0
    
    def _clip(self, x: Any, min_val: Any, max_val: Any) -> Union[int, float]:
        x, min_val, max_val = float(x), float(min_val), float(max_val)
        return max(min_val, min(max_val, x))
    
    def _perm(self, n: Any, k: Any) -> int:
        n, k = int(n), int(k)
        if k > n:
            return 0
        return math.perm(n, k)
    
    def _comb(self, n: Any, k: Any) -> int:
        return math.comb(int(n), int(k))
    
    def _fib(self, n: Any) -> int:
        n = int(n)
        if n < 0:
            raise ValueError("Fibonacci undefined for negative numbers")
        if n == 0:
            return 0
        a, b = 0, 1
        for _ in range(1, n):
            a, b = b, a + b
        return b
    
    def _is_prime(self, n: Any) -> bool:
        n = int(n)
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    def _next_prime(self, n: Any) -> int:
        n = int(n) + 1
        while not self._is_prime(n):
            n += 1
        return n
    
    def _prev_prime(self, n: Any) -> int:
        n = int(n) - 1
        if n < 2:
            raise ValueError("No previous prime")
        while not self._is_prime(n):
            n -= 1
            if n < 2:
                raise ValueError("No previous prime")
        return n
    
    def _primes(self, n: Any) -> List[int]:
        n = int(n)
        sieve = [True] * (n + 1)
        sieve[0] = sieve[1] = False
        for i in range(2, int(n**0.5) + 1):
            if sieve[i]:
                for j in range(i*i, n + 1, i):
                    sieve[j] = False
        return [i for i in range(2, n + 1) if sieve[i]]
    
    def _divisors(self, n: Any) -> List[int]:
        n = int(n)
        divs = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                divs.append(i)
                if i != n // i:
                    divs.append(n // i)
        return sorted(divs)
    
    def _digit_sum(self, n: Any) -> int:
        n = int(n)
        return sum(int(d) for d in str(abs(n)))
    
    def _reverse(self, n: Any) -> int:
        n = str(int(n))
        return int(n[::-1])
    
    def _is_palindrome(self, n: Any) -> bool:
        s = str(int(n))
        return s == s[::-1]
