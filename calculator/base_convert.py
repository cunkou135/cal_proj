import re
from typing import Union, Optional

class BaseConverter:
    def __init__(self):
        self.max_base = 36
        self.digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    
    def to_decimal(self, value: str, from_base: int = None) -> int:
        if from_base is None:
            from_base = self._detect_base(value)
        
        if from_base < 2 or from_base > self.max_base:
            raise ValueError(f"Base must be between 2 and {self.max_base}")
        
        value = value.lower().strip()
        
        if value.startswith('-'):
            sign = -1
            value = value[1:]
        else:
            sign = 1
        
        if '.' in value:
            integer_part, fractional_part = value.split('.')
            integer_result = self._convert_integer(integer_part, from_base)
            fractional_result = self._convert_fractional(fractional_part, from_base)
            return sign * (integer_result + fractional_result)
        
        return sign * self._convert_integer(value, from_base)
    
    def _convert_integer(self, value: str, base: int) -> int:
        result = 0
        for char in value:
            if char not in self.digits[:base]:
                raise ValueError(f"Invalid digit '{char}' for base {base}")
            result = result * base + self.digits.index(char)
        return result
    
    def _convert_fractional(self, value: str, base: int, precision: int = 10) -> float:
        result = 0.0
        for i, char in enumerate(value[:precision]):
            if char not in self.digits[:base]:
                raise ValueError(f"Invalid digit '{char}' for base {base}")
            digit_value = self.digits.index(char)
            result += digit_value / (base ** (i + 1))
        return result
    
    def from_decimal(self, value: Union[int, float], to_base: int, precision: int = 10) -> str:
        if to_base < 2 or to_base > self.max_base:
            raise ValueError(f"Base must be between 2 and {self.max_base}")
        
        if isinstance(value, float):
            if value < 0:
                sign = '-'
                value = abs(value)
            else:
                sign = ''
            
            integer_part = int(value)
            fractional_part = value - integer_part
            
            integer_result = self._from_integer(integer_part, to_base)
            
            if fractional_part > 0:
                fractional_result = self._from_fractional(fractional_part, to_base, precision)
                return f"{sign}{integer_result}.{fractional_result}"
            
            return f"{sign}{integer_result}" if sign else integer_result
        
        if value < 0:
            return '-' + self._from_integer(-value, to_base)
        
        return self._from_integer(value, to_base)
    
    def _from_integer(self, value: int, base: int) -> str:
        if value == 0:
            return '0'
        
        result = []
        while value > 0:
            result.append(self.digits[value % base])
            value //= base
        
        return ''.join(reversed(result))
    
    def _from_fractional(self, value: float, base: int, precision: int) -> str:
        result = []
        for _ in range(precision):
            value *= base
            digit = int(value)
            result.append(self.digits[digit])
            value -= digit
            if value == 0:
                break
        
        return ''.join(result)
    
    def convert(self, value: str, from_base: int, to_base: int) -> str:
        decimal_value = self.to_decimal(value, from_base)
        return self.from_decimal(decimal_value, to_base)
    
    def _detect_base(self, value: str) -> int:
        value = value.lower().strip()
        
        if value.startswith('0x') or value.startswith('-0x'):
            return 16
        elif value.startswith('0b') or value.startswith('-0b'):
            return 2
        elif value.startswith('0o') or value.startswith('-0o'):
            return 8
        
        return 10
    
    def format_number(self, value: Union[int, float], base: int, prefix: bool = True) -> str:
        result = self.from_decimal(value, base)
        
        if base == 16 and prefix:
            return '0x' + result
        elif base == 2 and prefix:
            return '0b' + result
        elif base == 8 and prefix:
            return '0o' + result
        
        return result
    
    def get_bit_length(self, value: int) -> int:
        if value == 0:
            return 0
        value = abs(value)
        length = 0
        while value > 0:
            length += 1
            value >>= 1
        return length
    
    def get_byte_size(self, value: int) -> int:
        bit_length = self.get_bit_length(value)
        return (bit_length + 7) // 8
    
    def is_palindrome(self, value: str, base: int = None) -> bool:
        if base is None:
            base = self._detect_base(value)
        
        normalized = value.lower().replace(' ', '').replace('-', '')
        if '.' in normalized:
            integer_part = normalized.split('.')[0]
            return integer_part == integer_part[::-1]
        
        return normalized == normalized[::-1]
    
    def digit_sum(self, value: str, base: int = None) -> int:
        decimal_value = self.to_decimal(value, base)
        return sum(int(d) for d in str(abs(decimal_value)))
