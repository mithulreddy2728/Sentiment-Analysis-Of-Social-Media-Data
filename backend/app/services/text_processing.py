import re
from collections import Counter

import emoji


URL_RE = re.compile(r"https?://\S+|www\.\S+")
MENTION_RE = re.compile(r"@\w+")
HASHTAG_RE = re.compile(r"#(\w+)")
NON_ALPHA_RE = re.compile(r"[^a-zA-Z\s]")
MULTISPACE_RE = re.compile(r"\s+")

STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "but",
    "for",
    "from",
    "has",
    "have",
    "i",
    "in",
    "is",
    "it",
    "its",
    "me",
    "my",
    "of",
    "on",
    "or",
    "so",
    "still",
    "the",
    "this",
    "to",
    "too",
    "very",
    "with",
}


def clean_text(text: str) -> str:
    no_emoji = emoji.replace_emoji(text, replace="")
    no_urls = URL_RE.sub(" ", no_emoji)
    no_mentions = MENTION_RE.sub(" ", no_urls)
    no_hashtags = HASHTAG_RE.sub(r"\1", no_mentions)
    alpha_only = NON_ALPHA_RE.sub(" ", no_hashtags)
    normalized = MULTISPACE_RE.sub(" ", alpha_only).strip().lower()
    return normalized


def extract_keywords(texts: list[str], limit: int = 8) -> list[tuple[str, int]]:
    counter: Counter[str] = Counter()
    for text in texts:
        tokens = [token for token in clean_text(text).split() if token not in STOPWORDS and len(token) > 2]
        counter.update(tokens)
    return counter.most_common(limit)
