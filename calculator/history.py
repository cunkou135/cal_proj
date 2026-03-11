import json
import os
from datetime import datetime
from typing import Any, List, Dict, Optional
from pathlib import Path

class HistoryManager:
    def __init__(self, max_entries: int = 1000, file_path: Optional[str] = None):
        self.max_entries = max_entries
        if file_path is None:
            self.file_path = Path.home() / '.calculator_history.json'
        else:
            self.file_path = Path(file_path)
        
        self.history: List[Dict[str, Any]] = []
        self.load()
    
    def add(self, expression: str, result: Any, success: bool = True, error: Optional[str] = None) -> None:
        entry = {
            'expression': expression,
            'result': str(result) if result is not None else None,
            'success': success,
            'error': error,
            'timestamp': datetime.now().isoformat(),
        }
        
        self.history.append(entry)
        
        if len(self.history) > self.max_entries:
            self.history = self.history[-self.max_entries:]
        
        self.save()
    
    def get(self, n: Optional[int] = None) -> List[Dict[str, Any]]:
        if n is None:
            return self.history.copy()
        return self.history[-n:] if n > 0 else self.history[:n]
    
    def get_last(self, n: int = 10) -> List[Dict[str, Any]]:
        return self.history[-n:] if n <= len(self.history) else self.history
    
    def search(self, query: str) -> List[Dict[str, Any]]:
        query = query.lower()
        results = []
        for entry in self.history:
            if query in entry['expression'].lower():
                results.append(entry)
        return results
    
    def clear(self) -> None:
        self.history.clear()
        self.save()
    
    def delete(self, index: int) -> None:
        if -len(self.history) <= index < len(self.history):
            self.history.pop(index)
            self.save()
    
    def save(self) -> None:
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Warning: Failed to save history: {e}")
    
    def load(self) -> None:
        try:
            if self.file_path.exists():
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    self.history = json.load(f)
        except Exception as e:
            print(f"Warning: Failed to load history: {e}")
            self.history = []
    
    def export(self, filepath: str) -> None:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)
    
    def import_(self, filepath: str) -> None:
        with open(filepath, 'r', encoding='utf-8') as f:
            self.history = json.load(f)
        self.save()
    
    def get_stats(self) -> Dict[str, Any]:
        total = len(self.history)
        successful = sum(1 for e in self.history if e['success'])
        failed = total - successful
        
        return {
            'total': total,
            'successful': successful,
            'failed': failed,
            'success_rate': successful / total if total > 0 else 0,
        }
    
    def format_entry(self, entry: Dict[str, Any], index: int) -> str:
        timestamp = entry.get('timestamp', '')
        try:
            dt = datetime.fromisoformat(timestamp)
            timestamp = dt.strftime('%Y-%m-%d %H:%M:%S')
        except:
            pass
        
        if entry['success']:
            return f"[{index}] {timestamp}\n  {entry['expression']} = {entry['result']}"
        else:
            return f"[{index}] {timestamp}\n  {entry['expression']} -> Error: {entry.get('error', 'Unknown error')}"
    
    def __len__(self) -> int:
        return len(self.history)
    
    def __str__(self) -> str:
        if not self.history:
            return "History is empty"
        
        lines = ["=" * 50, "Calculation History", "=" * 50]
        for i, entry in enumerate(reversed(self.history)):
            lines.append(self.format_entry(entry, len(self.history) - 1 - i))
            lines.append("")
        
        return "\n".join(lines)
