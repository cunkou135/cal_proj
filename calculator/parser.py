import math
import operator
import re
from typing import TYPE_CHECKING, Callable, Dict, Any, List, Optional

if TYPE_CHECKING:
    from .mathlib import MathLib
    from .variables import VariableManager

class Parser:
    def __init__(self, mathlib: 'MathLib', variables: 'VariableManager'):
        self.mathlib = mathlib
        self.variables = variables
        self.operators: Dict[str, Callable[[Any, Any], Any]] = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '//': operator.floordiv,
            '%': operator.mod,
            '**': operator.pow,
        }
        self.comparators: Dict[str, Callable[[Any, Any], bool]] = {
            '==': operator.eq,
            '!=': operator.ne,
            '<': operator.lt,
            '>': operator.gt,
            '<=': operator.le,
            '>=': operator.ge,
        }
        self.unary_ops: Dict[str, Callable[[Any], Any]] = {
            '-': operator.neg,
            '+': operator.pos,
        }
    
    def parse(self, expr: str) -> Any:
        expr = expr.strip()
        if not expr:
            raise ValueError("Empty expression")
        
        result = self._parse_logic(expr)
        return result
    
    def _parse_logic(self, expr: str) -> Any:
        expr = expr.strip()
        
        or_parts = self._split_by_operator(expr, '||')
        if len(or_parts) > 1:
            return any(self._parse_logic(p) for p in or_parts)
        
        and_parts = self._split_by_operator(expr, '&&')
        if len(and_parts) > 1:
            return all(self._parse_logic(p) for p in and_parts)
        
        return self._parse_comparison(expr)
    
    def _parse_comparison(self, expr: str) -> Any:
        for op in ['>=', '<=', '!=', '==', '>', '<']:
            if op in expr:
                parts = expr.split(op)
                if len(parts) == 2:
                    left = self._parse_comparison(parts[0])
                    right = self._parse_comparison(parts[1])
                    return self.comparators[op](left, right)
        
        return self._parse_add_sub(expr)
    
    def _parse_add_sub(self, expr: str) -> Any:
        expr = expr.strip()
        
        depth = 0
        for i in range(len(expr) - 1, -1, -1):
            if expr[i] == ')':
                depth += 1
            elif expr[i] == '(':
                depth -= 1
            elif depth == 0 and expr[i] in '+-' and i > 0:
                if expr[i] == '-' and i == 0:
                    continue
                left = expr[:i]
                right = expr[i+1:]
                if left:
                    left_val = self._parse_add_sub(left)
                else:
                    left_val = 0
                right_val = self._parse_add_sub(right)
                if expr[i] == '+':
                    return left_val + right_val
                else:
                    return left_val - right_val
        
        return self._parse_mul_div(expr)
    
    def _parse_mul_div(self, expr: str) -> Any:
        expr = expr.strip()
        
        depth = 0
        i = 0
        while i < len(expr):
            if expr[i] == '(':
                depth += 1
            elif expr[i] == ')':
                depth -= 1
            elif depth == 0:
                if i < len(expr) - 1 and expr[i:i+2] == '**':
                    i += 2
                    continue
                if i < len(expr) - 1 and expr[i:i+2] == '//':
                    left = expr[:i]
                    right = expr[i+2:]
                    left_val = self._parse_mul_div(left)
                    right_val = self._parse_mul_div(right)
                    return left_val // right_val
                if expr[i] in '*/%':
                    left = expr[:i]
                    right = expr[i+1:]
                    left_val = self._parse_mul_div(left)
                    right_val = self._parse_mul_div(right)
                    if expr[i] == '*':
                        return left_val * right_val
                    elif expr[i] == '/':
                        if right_val == 0:
                            raise ValueError("Division by zero")
                        return left_val / right_val
                    elif expr[i] == '%':
                        return left_val % right_val
            i += 1
        
        return self._parse_power(expr)
    
    def _parse_power(self, expr: str) -> Any:
        expr = expr.strip()
        
        depth = 0
        i = 0
        while i < len(expr):
            if expr[i] == '(':
                depth += 1
            elif expr[i] == ')':
                depth -= 1
            elif depth == 0 and i < len(expr) - 1 and expr[i:i+2] == '**':
                left = expr[:i]
                right = expr[i+2:]
                left_val = self._parse_unary(left)
                right_val = self._parse_power(right)
                return left_val ** right_val
            i += 1
        
        return self._parse_unary(expr)
    
    def _parse_unary(self, expr: str) -> Any:
        expr = expr.strip()
        
        if expr.startswith('-'):
            return -self._parse_unary(expr[1:])
        if expr.startswith('+'):
            return self._parse_unary(expr[1:])
        
        return self._parse_primary(expr)
    
    def _parse_primary(self, expr: str) -> Any:
        expr = expr.strip()
        
        if expr.startswith('(') and expr.endswith(')'):
            return self._parse_logic(expr[1:-1])
        
        if expr.startswith('[') and expr.endswith(']'):
            items = expr[1:-1].split(',')
            return [self._parse_logic(item.strip()) for item in items if item.strip()]
        
        func_match = re.match(r'(\w+)\s*\((.*)\)\s*$', expr, re.DOTALL)
        if func_match:
            func_name = func_match.group(1)
            args_str = func_match.group(2)
            return self._call_function(func_name, args_str)
        
        return self._parse_number_or_var(expr)
    
    def _call_function(self, func_name: str, args_str: str) -> Any:
        args = []
        kwargs = {}
        
        if args_str.strip():
            depth = 0
            current = ''
            for char in args_str:
                if char == ',' and depth == 0:
                    args.append(current.strip())
                    current = ''
                else:
                    if char == '(':
                        depth += 1
                    elif char == ')':
                        depth -= 1
                    current += char
            if current.strip():
                args.append(current.strip())
        
        parsed_args = []
        parsed_kwargs = {}
        
        for arg in args:
            if '=' in arg and not arg.startswith('='):
                key, value = arg.split('=', 1)
                key = key.strip()
                value = value.strip()
                parsed_kwargs[key] = self._parse_logic(value)
            else:
                parsed_args.append(self._parse_logic(arg))
        
        if func_name in self.mathlib.functions:
            return self.mathlib.functions[func_name](*parsed_args, **parsed_kwargs)
        
        if hasattr(math, func_name):
            return getattr(math, func_name)(*parsed_args, **parsed_kwargs)
        
        raise ValueError(f"Unknown function: {func_name}")
    
    def _parse_number_or_var(self, expr: str) -> Any:
        expr = expr.strip()
        
        if expr.lower() in ('true', 'false'):
            return expr.lower() == 'true'
        
        if expr.lower() == 'pi':
            return math.pi
        
        if expr.lower() == 'e':
            return math.e
        
        try:
            if '.' in expr:
                return float(expr)
            return int(expr)
        except ValueError:
            pass
        
        if self.variables.has(expr):
            return self.variables.get(expr)
        
        raise ValueError(f"Unknown variable or number: {expr}")
    
    def _split_by_operator(self, expr: str, op: str) -> List[str]:
        parts = []
        depth = 0
        current = ''
        
        for char in expr:
            if char == '(':
                depth += 1
            elif char == ')':
                depth -= 1
            
            if depth == 0 and expr.startswith(op, expr.index(current + char) - len(current) + 1 if current else 0):
                if op in current + char:
                    parts.append(current)
                    current = ''
                    continue
            
            current += char
        
        parts.append(current)
        
        result = []
        temp = ''
        for part in parts:
            if op in part and not (part.startswith('"') and part.endswith('"')):
                if temp:
                    result.append(temp)
                    temp = ''
                result.append(part)
            else:
                temp = part
        if temp:
            result.append(temp)
        
        if len(result) <= 1 and op in expr:
            return [expr]
        
        return [expr] if op not in expr else [p.strip() for p in result if p.strip()]
