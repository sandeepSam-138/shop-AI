import re  # regular expressions
from typing import List  # type hinting for lists

# Make spaCy mandatory: import at module load and fail fast if missing.
try:
    import spacy     
except Exception as e:
    raise ImportError(
        "spaCy is required for this project. Install it with:\n"
        "  python -m pip install spacy"
    ) from e

# Use a blank English pipeline (tokenizer only). No model download required.
_NLP = spacy.blank("en")

PUNCT_RE = re.compile(r"[\.,;:!\?\(\)\[\]\{\}\-]") # regex to match punctuation

STOPWORDS = { # this is a set of common stopwords (kept identical to preserve outputs)
    "i", "we", "want", "to", "buy", "and", "or", "please", "get", "need",
    "some", "a", "an", "of", "for", "me", "like", "the", "that", "this",
}


def normalize_text(text: str) -> str: # function to normalize text
    text = text.lower()
    text = PUNCT_RE.sub(" ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def tokenize(text: str) -> List[str]:  # function to tokenize text
    # Keep normalization identical to the original implementation
    text = normalize_text(text)

    # Always use spaCy tokenizer; no fallback
    doc = _NLP.make_doc(text)
    tokens = [t.text for t in doc if not t.is_space and t.text]
    # Apply the same stopword filtering as before
    tokens = [t for t in tokens if t not in STOPWORDS]
    return tokens


def generate_ngrams(tokens: List[str], n: int) -> List[str]: # function to generate n-grams
    return [" ".join(tokens[i:i+n]) for i in range(len(tokens) - n + 1)]
