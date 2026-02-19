from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path
import os
import sys
import argparse
import subprocess

from .nlp_utils import tokenize, generate_ngrams
from .db import ProductDB

ROOT = Path(__file__).resolve().parents[1] 
DATA = ROOT / "data" / "products.json"
RECEIPTS_DIR = ROOT / "receipts"

class SupermarketChatbot: # class for the chatbot
    def __init__(self, db_path: str = str(DATA)): # type hinting for string
        self.db = ProductDB(db_path)

    def extract_items(self, user_input: str) -> List[str]: # type hinting for list of strings
        tokens = tokenize(user_input)
        # Try trigrams, then bigrams, then unigrams to catch multi-word items first
        found: List[str] = []
        consumed = set()
        for n in (3, 2, 1):
            ngrams = generate_ngrams(tokens, n)
            for i, ng in enumerate(ngrams):
                # skip if any token already consumed by longer match
                span = tuple(range(i, i+n))
                if any(idx in consumed for idx in span):
                    continue
                if self.db.lookup([ng]):
                    found.append(ng)
                    consumed.update(span)
        return found

    def handle_query(self, user_input: str) -> Dict[str, int]: # type hinting for dict
        candidates = self.extract_items(user_input)
        mapping = self.db.lookup(candidates)
        return mapping

    def format_response(self, mapping: Dict[str, int]) -> str: # type hinting for dict
        if not mapping:
            return "Sorry, I couldn't find those items in our store database."
        lines = ["Here are the shelf locations:"]
        for name, shelf in sorted(mapping.items()):
            lines.append(f"- {name} -> Shelf {shelf}")
        return "\n".join(lines)

    def save_receipt(self, mapping: Dict[str, int]) -> Path: # type hinting for dict
        RECEIPTS_DIR.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = RECEIPTS_DIR / f"shelf_list_{ts}.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.format_response(mapping) + "\n")
        return path

    def print_receipt(self, file_path: Path) -> bool:
        # On Windows, simplest is to use Notepad's /p switch to print default printer
        try:
            if os.name == "nt":
                subprocess.run(["notepad.exe", "/p", str(file_path)], check=False)
                return True
        except Exception:
            pass
        return False


def main(): # type hinting for function
    parser = argparse.ArgumentParser(description="Supermarket Assistant Chatbot")
    parser.add_argument("-t", "--text", help="Shopping list text to process (non-interactive)")
    parser.add_argument("--save", action="store_true", help="Save the result receipt to a file")
    parser.add_argument("--print", dest="do_print", action="store_true", help="Print the receipt (implies --save)")
    parser.add_argument("--db", default=str(DATA), help="Path to products JSON database")
    args = parser.parse_args()

    bot = SupermarketChatbot(db_path=args.db)

    # Determine input source
    if args.text:
        user_input = args.text
    else:
        if not sys.stdin.isatty():
            # Read all from piped/stdin
            user_input = sys.stdin.read().strip()
            if not user_input:
                print("No input received on stdin.")
                return
        else:
            print("Welcome to the Supermarket Assistant! Type your shopping list.")
            print("Example: I want to buy apples, milk, and detergent.")
            try:
                user_input = input("> ")
            except EOFError:
                print("No input received.")
                return

    mapping = bot.handle_query(user_input)
    response = bot.format_response(mapping)
    print("\n" + response)

    # Non-interactive save/print flags
    if args.do_print:
        args.save = True
    saved_path: Optional[Path] = None
    if args.save or args.do_print:
        if mapping:
            saved_path = bot.save_receipt(mapping)
            print(f"Saved to {saved_path}")
        else:
            print("Nothing to save (no recognized items).")
    if args.do_print and saved_path is not None:
        printed = bot.print_receipt(saved_path)
        if printed:
            print("Sent to default printer.")
        else:
            print("Printing not available. You can print the saved file manually.")

    # Interactive prompt for save/print only when stdin is a TTY and no flags given
    if sys.stdin.isatty() and not (args.save or args.do_print):
        if mapping:
            save = input("\nSave and print receipt? (y/N): ").strip().lower()
            if save == "y":
                path = bot.save_receipt(mapping)
                print(f"Saved to {path}")
                printed = bot.print_receipt(path)
                if printed:
                    print("Sent to default printer.")
                else:
                    print("Printing not available. You can print the saved file manually.")

if __name__ == "__main__":
    main()
