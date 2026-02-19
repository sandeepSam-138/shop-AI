# Supermarket Assistant Chatbot

A simple NLP-powered chatbot to help customers find shelf locations for items in a supermarket.

## Features
- Type a natural sentence with items (e.g., "I want to buy apples, milk, and detergent").
- NLP pipeline: normalization, tokenization, stopword removal, n-gram matching.
- Matches items and synonyms from a small JSON product DB.
- Displays shelf numbers, saves a receipt, and can attempt to print on Windows.

## Requirements
- Python 3.9+
- spaCy (mandatory; used for tokenization). The app will not start without spaCy.
	- No language model download is required; the code uses `spacy.blank("en")` (tokenizer only).

## Installation (Windows bash)

Option A — with requirements.txt (recommended):

```bash
python -m pip install -r requirements.txt
```

Option B — install spaCy directly:

```bash
python -m pip install spacy
```

Verify spaCy is available (optional):

```bash
python -c "import src.nlp_utils as n; print('spaCy import OK')"
```

## Quick Start

```bash
# Run the chatbot
python -m src.chatbot
 
# Non-interactive usage (use a flag)
python -m src.chatbot --text "I want to buy apples, milk, and detergent."

# Or pipe input
echo "I want to buy apples, milk, and detergent." | python -m src.chatbot

# Save a receipt
python -m src.chatbot --text "apples, milk, detergent" --save

# Save and print (Windows default printer)
python -m src.chatbot --text "apples, milk, detergent" --print
```

## GUI Interface

You can also use a simple desktop GUI built with Tkinter:

```bash
python -m src.gui_app
```

Type your shopping list in the input, click "Find Shelves", then optionally "Save Receipt" or "Print Receipt" (Windows default printer required).

Example input:

```
I want to buy apples, milk, and detergent.
```

Expected output:

```
Here are the shelf locations:
- apple -> Shelf 1
- milk -> Shelf 3
- detergent -> Shelf 5
```

A text receipt will be saved to the `receipts/` folder when you choose to save.

## Project Structure
```
├── data/
│   └── products.json
├── receipts/
├── requirements.txt
├── src/
│   ├── chatbot.py
│   ├── db.py
│   └── nlp_utils.py
└── README.md
```

## New Computer Setup
1) Install Python (3.9+)
2) Install dependencies (choose one):
	- Recommended: `python -m pip install -r requirements.txt`
	- Or minimal: `python -m pip install spacy`
3) Run either the CLI or GUI (see Quick Start and GUI sections above).

If spaCy isn’t installed, the program will exit immediately with an ImportError explaining how to install it.

## Extending NLP
- Expand the product synonyms in `data/products.json`.

## Printing Notes (Windows)
The app uses `notepad.exe /p <file>` to send the receipt to the default printer. If it doesn't print, open the saved file in Notepad and print manually.
