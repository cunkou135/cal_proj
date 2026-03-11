import json
from typing import Any, Dict, Optional, List, Callable
from pathlib import Path

class VariableManager:
    def __init__(self, file_path: Optional[str] = None):
        if file_path is None:
            self.file_path = Path.home() / '.calculator_variables.json'
        else:
            self.file_path = Path(file_path)
        
        self.variables: Dict[str, Any] = {
            'pi': 3.141592653589793,
            'e': 2.718281828459045,
            'phi': 1.618033988749895,
        }
        
        self.functions: Dict[str, Dict[str, Any]] = {}
        self.load()
    
    def set(self, name: str, value: Any) -> None:
        if not name.isidentifier():
            raise ValueError(f"Invalid variable name: {name}")
        
        self.variables[name] = value
        self.save()
    
    def get(self, name: str) -> Any:
        if name not in self.variables:
            raise ValueError(f"Unknown variable: {name}")
        return self.variables[name]
    
    def has(self, name: str) -> bool:
        return name in self.variables
    
    def delete(self, name: str) -> None:
        if name in ['pi', 'e', 'phi']:
            raise ValueError(f"Cannot delete built-in constant: {name}")
        if name in self.variables:
            del self.variables[name]
            self.save()
    
    def clear(self) -> None:
        self.variables = {
            'pi': 3.141592653589793,
            'e': 2.718281828459045,
            'phi': 1.618033988749895,
        }
        self.save()
    
    def list_all(self) -> Dict[str, Any]:
        return self.variables.copy()
    
    def add_function(self, name: str, params: List[str], body: str) -> None:
        if not name.isidentifier():
            raise ValueError(f"Invalid function name: {name}")
        
        self.functions[name] = {
            'params': params,
            'body': body,
        }
        self.save()
    
    def get_function(self, name: str) -> Optional[Dict[str, Any]]:
        return self.functions.get(name)
    
    def delete_function(self, name: str) -> None:
        if name in self.functions:
            del self.functions[name]
            self.save()
    
    def list_functions(self) -> Dict[str, Dict[str, Any]]:
        return self.functions.copy()
    
    def save(self) -> None:
        try:
            data = {
                'variables': self.variables,
                'functions': self.functions,
            }
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Warning: Failed to save variables: {e}")
    
    def load(self) -> None:
        try:
            if self.file_path.exists():
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.variables.update(data.get('variables', {}))
                    self.functions.update(data.get('functions', {}))
        except Exception as e:
            print(f"Warning: Failed to load variables: {e}")
    
    def __len__(self) -> int:
        return len(self.variables)
    
    def __str__(self) -> str:
        lines = ["Variables:"]
        for name, value in sorted(self.variables.items()):
            lines.append(f"  {name} = {value}")
        
        if self.functions:
            lines.append("\nFunctions:")
            for name, func in self.functions.items():
                lines.append(f"  {name}({', '.join(func['params'])})")
        
        return "\n".join(lines)
