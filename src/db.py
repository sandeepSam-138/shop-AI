import json
from typing import Dict, List, Tuple
from pathlib import Path

class ProductDB: # class to handle product database
    def __init__(self, json_path: str): # type hinting for string
        self.json_path = Path(json_path)
        with open(self.json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.products = data.get("products", [])
        
        self.index: Dict[str, Tuple[str, int]] = {}
        for p in self.products:
            name = p["name"].lower()
            shelf = int(p["shelf"])
            self.index[name] = (name, shelf)
            for s in p.get("synonyms", []):
                self.index[s.lower()] = (name, shelf)

    def lookup(self, terms: List[str]) -> Dict[str, int]: # type hinting for list and dict
        result: Dict[str, int] = {}
        for t in terms:
            key = t.lower()
            if key in self.index:
                name, shelf = self.index[key]
                result[name] = shelf
        return result
