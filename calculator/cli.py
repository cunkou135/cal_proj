#!/usr/bin/env python3
import sys
import re
from calculator import (
    Parser, MathLib, UnitConverter, HistoryManager,
    VariableManager, BaseConverter, Statistics
)

class Calculator:
    def __init__(self):
        self.mathlib = MathLib()
        self.variables = VariableManager()
        self.parser = Parser(self.mathlib, self.variables)
        self.converter = UnitConverter()
        self.history = HistoryManager()
        self.base_converter = BaseConverter()
        self.stats = Statistics()
        
        self.commands = {
            'help': self.cmd_help,
            '?': self.cmd_help,
            'clear': self.cmd_clear,
            'history': self.cmd_history,
            'vars': self.cmd_vars,
            'funcs': self.cmd_funcs,
            'set': self.cmd_set,
            'del': self.cmd_del,
            'conv': self.cmd_convert,
            'convert': self.cmd_convert,
            'base': self.cmd_base,
            'stat': self.cmd_stat,
            'stats': self.cmd_stat,
            'exit': self.cmd_exit,
            'quit': self.cmd_exit,
            'load': self.cmd_load,
            'save': self.cmd_save,
            'const': self.cmd_const,
            'math': self.cmd_math,
        }
    
    def evaluate(self, expr: str):
        expr = expr.strip()
        
        if not expr:
            return None
        
        if expr.startswith('!'):
            return self._execute_command(expr[1:])
        
        try:
            result = self.parser.parse(expr)
            self.history.add(expr, result, success=True)
            return result
        except Exception as e:
            self.history.add(expr, None, success=False, error=str(e))
            raise
    
    def _execute_command(self, cmd: str) -> str:
        cmd = cmd.strip()
        
        parts = cmd.split(None, 1)
        command = parts[0].lower() if parts else ''
        args = parts[1] if len(parts) > 1 else ''
        
        if command in self.commands:
            return self.commands[command](args)
        
        return f"Unknown command: {command}. Type !help for available commands."
    
    def cmd_help(self, args: str) -> str:
        help_text = """
╔══════════════════════════════════════════════════════════════╗
║                    Calculator Help                           ║
╠══════════════════════════════════════════════════════════════╣
║  Basic Operations:                                            ║
║    + - * /          Addition, subtraction, multiplication     ║
║    // %            Integer division, modulo                  ║
║    **              Exponentiation                            ║
║    ( )             Grouping                                  ║
║                                                                  ║
║  Comparison Operators:                                        ║
║    == != < > <= >=  Comparisons (return True/False)            ║
║    && ||           Logical AND, OR                            ║
║                                                                  ║
║  Built-in Constants:                                           ║
║    pi, e, phi       Mathematical constants                    ║
║                                                                  ║
║  Math Functions (use deg=True for degrees):                    ║
║    sin, cos, tan, asin, acos, atan, atan2                    ║
║    sinh, cosh, tanh                                             ║
║    sqrt, cbrt, abs, ln, log, log10, log2, exp                 ║
║    floor, ceil, round, sign, clip                             ║
║    fact(n), factorial, gcd, lcm, pow, mod                     ║
║    perm(n,k), comb(n,k), hypot                                ║
║    fib(n), prime(n), isprime(n), primes(n)                    ║
║    divisors(n), digit_sum(n), rev(n), palindrome(n)           ║
║    min, max, sum, avg, mean, median, std, variance, range      ║
║    deg(rad), rad(deg)                                          ║
║    rand(), randint(a,b)                                        ║
║                                                                  ║
║  Commands (prefix with !):                                     ║
║    !help, !?           Show this help                          ║
║    !clear, !cls        Clear screen                           ║
║    !history, !hist     Show calculation history               ║
║    !vars               List variables                          ║
║    !set name=value     Set variable                            ║
║    !del name           Delete variable                         ║
║    !conv value unit1 unit2 [category]  Unit conversion        ║
║    !base num from_base [to_base]     Base conversion         ║
║    !stat data...       Statistics on data                     ║
║    !const              List constants                          ║
║    !math               List math functions                    ║
║    !exit, !quit        Exit calculator                         ║
║                                                                  ║
║  Examples:                                                     ║
║    !set x=10                                                     ║
║    sin(30, deg=True)                                            ║
║    !conv 100 km m                                               ║
║    !base ff 16 10                                               ║
║    !stat 1 2 3 4 5                                              ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════╝
"""
        return help_text.strip()
    
    def cmd_clear(self, args: str) -> str:
        print("\n" + "=" * 60)
        return None
    
    def cmd_history(self, args: str) -> str:
        n = 10
        if args.strip():
            try:
                n = int(args.strip())
            except ValueError:
                return "Invalid number format"
        
        entries = self.history.get_last(n)
        
        if not entries:
            return "No history yet"
        
        lines = ["History:"]
        for i, entry in enumerate(reversed(entries)):
            if entry['success']:
                lines.append(f"  [{i+1}] {entry['expression']} = {entry['result']}")
            else:
                lines.append(f"  [{i+1}] {entry['expression']} -> Error")
        
        return "\n".join(lines)
    
    def cmd_vars(self, args: str) -> str:
        all_vars = self.variables.list_all()
        
        if not all_vars:
            return "No variables defined"
        
        lines = ["Variables:"]
        for name, value in sorted(all_vars.items()):
            lines.append(f"  {name} = {value}")
        
        return "\n".join(lines)
    
    def cmd_funcs(self, args: str) -> str:
        funcs = self.variables.list_functions()
        
        if not funcs:
            return "No user functions defined"
        
        lines = ["User Functions:"]
        for name, func in funcs.items():
            lines.append(f"  {name}({', '.join(func['params'])})")
        
        return "\n".join(lines)
    
    def cmd_set(self, args: str) -> str:
        if '=' not in args:
            return "Usage: !set name=value"
        
        name, value = args.split('=', 1)
        name = name.strip()
        value = value.strip()
        
        try:
            result = self.parser.parse(value)
            self.variables.set(name, result)
            return f"Set {name} = {result}"
        except Exception as e:
            return f"Error: {e}"
    
    def cmd_del(self, args: str) -> str:
        name = args.strip()
        
        if not name:
            return "Usage: !del name"
        
        try:
            self.variables.delete(name)
            return f"Deleted variable: {name}"
        except Exception as e:
            return f"Error: {e}"
    
    def cmd_convert(self, args: str) -> str:
        parts = args.strip().split()
        
        if len(parts) < 3:
            return "Usage: !conv value unit1 unit2 [category]"
        
        value = float(parts[0])
        from_unit = parts[1]
        to_unit = parts[2]
        category = parts[3] if len(parts) > 3 else None
        
        try:
            result = self.converter.convert(value, from_unit, to_unit, category)
            return f"{value} {from_unit} = {result} {to_unit}"
        except Exception as e:
            return f"Error: {e}"
    
    def cmd_base(self, args: str) -> str:
        parts = args.strip().split()
        
        if len(parts) < 2:
            return "Usage: !base num from_base [to_base]"
        
        num = parts[0]
        from_base = int(parts[1])
        
        if len(parts) > 2:
            to_base = int(parts[2])
            try:
                result = self.base_converter.convert(num, from_base, to_base)
                return f"{num} (base {from_base}) = {result} (base {to_base})"
            except Exception as e:
                return f"Error: {e}"
        else:
            try:
                result = self.base_converter.to_decimal(num, from_base)
                return f"{num} (base {from_base}) = {result} (decimal)"
            except Exception as e:
                return f"Error: {e}"
    
    def cmd_stat(self, args: str) -> str:
        if not args.strip():
            return "Usage: !stat data1 data2 ..."
        
        try:
            data = [float(x) for x in args.strip().split()]
            summary = self.stats.summary(data)
            
            lines = ["Statistics:"]
            for key, value in summary.items():
                if isinstance(value, float):
                    lines.append(f"  {key}: {value:.6f}")
                else:
                    lines.append(f"  {key}: {value}")
            
            return "\n".join(lines)
        except Exception as e:
            return f"Error: {e}"
    
    def cmd_const(self, args: str) -> str:
        return """Constants:
  pi  = 3.141592653589793
  e   = 2.718281828459045
  phi = 1.618033988749895 (Golden ratio)"""
    
    def cmd_math(self, args: str) -> str:
        return """Math Functions:
  Trigonometric: sin, cos, tan, asin, acos, atan, atan2, sinh, cosh, tanh
  Log/Exp: ln, log, log10, log2, exp
  Roots: sqrt, cbrt
  Rounding: floor, ceil, round, sign, clip
  Number Theory: fact, factorial, gcd, lcm, prime, isprime, nextprime, prevprime
  primes, divisors, digit_sum, rev, palindrome
  Combinatorics: perm, comb
  Statistical: min, max, sum, avg, mean, median, std, variance, range
  Other: abs, pow, mod, hypot, deg, rad, rand, randint, fib"""
    
    def cmd_exit(self, args: str) -> str:
        print("Goodbye!")
        sys.exit(0)
    
    def cmd_load(self, args: str) -> str:
        if not args.strip():
            return "Usage: !load filename"
        
        try:
            self.history.import_(args.strip())
            return f"Loaded history from {args.strip()}"
        except Exception as e:
            return f"Error: {e}"
    
    def cmd_save(self, args: str) -> str:
        if not args.strip():
            return "Usage: !save filename"
        
        try:
            self.history.export(args.strip())
            return f"Saved history to {args.strip()}"
        except Exception as e:
            return f"Error: {e}"


def main():
    print("=" * 60)
    print("              Advanced Calculator v1.0")
    print("=" * 60)
    print("Type !help for available commands\n")
    
    calc = Calculator()
    
    while True:
        try:
            expr = input("calc> ").strip()
            
            if not expr:
                continue
            
            if expr.startswith('!'):
                result = calc._execute_command(expr[1:])
                if result:
                    print(result)
                continue
            
            result = calc.evaluate(expr)
            
            if result is not None:
                print(f"= {result}")
        
        except KeyboardInterrupt:
            print("\nUse !exit to quit")
        except EOFError:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")


if __name__ == '__main__':
    main()
