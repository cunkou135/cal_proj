from typing import Dict, Any, Optional

class UnitConverter:
    def __init__(self):
        self.conversions: Dict[str, Dict[str, float]] = {
            'length': {
                'm': 1.0,
                'km': 1000.0,
                'cm': 0.01,
                'mm': 0.001,
                'mi': 1609.344,
                'yd': 0.9144,
                'ft': 0.3048,
                'in': 0.0254,
                'nm': 1e-9,
                'um': 1e-6,
            },
            'mass': {
                'kg': 1.0,
                'g': 0.001,
                'mg': 1e-6,
                'ug': 1e-9,
                'lb': 0.453592,
                'oz': 0.0283495,
                'ton': 1000.0,
                'st': 6.35029,
            },
            'temperature': {
                'c': 1.0,
                'f': 1.0,
                'k': 1.0,
            },
            'volume': {
                'l': 1.0,
                'ml': 0.001,
                'm3': 1000.0,
                'cm3': 0.001,
                'gal': 3.78541,
                'qt': 0.946353,
                'pt': 0.473176,
                'cup': 0.236588,
                'floz': 0.0295735,
            },
            'area': {
                'm2': 1.0,
                'km2': 1e6,
                'cm2': 1e-4,
                'mm2': 1e-6,
                'ha': 10000.0,
                'acre': 4046.86,
                'ft2': 0.092903,
                'in2': 0.00064516,
                'mi2': 2.59e6,
            },
            'speed': {
                'm/s': 1.0,
                'km/h': 0.277778,
                'mph': 0.44704,
                'ft/s': 0.3048,
                'knot': 0.514444,
            },
            'time': {
                's': 1.0,
                'ms': 0.001,
                'us': 1e-6,
                'ns': 1e-9,
                'min': 60.0,
                'h': 3600.0,
                'd': 86400.0,
                'w': 604800.0,
                'y': 31536000.0,
            },
            'pressure': {
                'pa': 1.0,
                'kpa': 1000.0,
                'mpa': 1e6,
                'bar': 100000.0,
                'atm': 101325.0,
                'psi': 6894.76,
                'mmhg': 133.322,
                'torr': 133.322,
            },
            'energy': {
                'j': 1.0,
                'kj': 1000.0,
                'cal': 4.184,
                'kcal': 4184.0,
                'wh': 3600.0,
                'kwh': 3.6e6,
                'ev': 1.602e-19,
                'btu': 1055.06,
            },
            'power': {
                'w': 1.0,
                'kw': 1000.0,
                'mw': 1e-3,
                'hp': 745.7,
                'ps': 735.499,
            },
            'data': {
                'b': 1.0,
                'kb': 1024.0,
                'mb': 1024.0**2,
                'gb': 1024.0**3,
                'tb': 1024.0**4,
                'pb': 1024.0**5,
                'bit': 0.125,
                'kbit': 128.0,
                'mbit': 131072.0,
                'gbit': 134217728.0,
            },
        }
    
    def convert(self, value: Any, from_unit: str, to_unit: str, category: Optional[str] = None) -> float:
        value = float(value)
        from_unit = from_unit.lower().strip()
        to_unit = to_unit.lower().strip()
        
        if category is None:
            for cat, units in self.conversions.items():
                if from_unit in units and to_unit in units:
                    category = cat
                    break
            if category is None:
                raise ValueError(f"Cannot find conversion from {from_unit} to {to_unit}")
        
        if category not in self.conversions:
            raise ValueError(f"Unknown category: {category}")
        
        units = self.conversions[category]
        
        if from_unit not in units:
            raise ValueError(f"Unknown unit: {from_unit} in category {category}")
        if to_unit not in units:
            raise ValueError(f"Unknown unit: {to_unit} in category {category}")
        
        if category == 'temperature':
            return self._convert_temp(value, from_unit, to_unit)
        
        base_value = value * units[from_unit]
        result = base_value / units[to_unit]
        return result
    
    def _convert_temp(self, value: float, from_unit: str, to_unit: str) -> float:
        if from_unit == to_unit:
            return value
        
        if from_unit == 'c':
            celsius = value
        elif from_unit == 'f':
            celsius = (value - 32) * 5/9
        elif from_unit == 'k':
            celsius = value - 273.15
        else:
            raise ValueError(f"Unknown temperature unit: {from_unit}")
        
        if to_unit == 'c':
            return celsius
        elif to_unit == 'f':
            return celsius * 9/5 + 32
        elif to_unit == 'k':
            return celsius + 273.15
        else:
            raise ValueError(f"Unknown temperature unit: {to_unit}")
    
    def list_categories(self) -> list:
        return list(self.conversions.keys())
    
    def list_units(self, category: str) -> list:
        if category not in self.conversions:
            raise ValueError(f"Unknown category: {category}")
        return list(self.conversions[category].keys())
    
    def get_conversion_str(self, value: Any, from_unit: str, to_unit: str) -> str:
        result = self.convert(value, from_unit, to_unit)
        return f"{value} {from_unit} = {result} {to_unit}"
