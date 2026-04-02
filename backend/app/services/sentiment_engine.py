from functools import lru_cache
from typing import Literal

from transformers import pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from app.core.config import get_settings


SentimentLabel = Literal["positive", "negative", "neutral"]
EmotionLabel = Literal["joy", "anger", "sadness", "fear", "surprise", "neutral"]


class SentimentEngine:
    def __init__(self) -> None:
        self.vader = SentimentIntensityAnalyzer()
        self.transformer = None

    def _load_transformer(self):
        if self.transformer is None:
            settings = get_settings()
            self.transformer = pipeline(
                "sentiment-analysis",
                model=settings.sentiment_model_name,
            )
        return self.transformer

    def analyze(self, text: str) -> tuple[SentimentLabel, float]:
        try:
            classifier = self._load_transformer()
            result = classifier(text[:512])[0]
            label = "positive" if result["label"].upper() == "POSITIVE" else "negative"
            score = float(result["score"])
            if score < 0.6:
                return "neutral", round((score - 0.5) * 2, 3)
            return label, round(score if label == "positive" else -score, 3)
        except Exception:
            scores = self.vader.polarity_scores(text)
            compound = scores["compound"]
            if compound >= 0.2:
                return "positive", round(compound, 3)
            if compound <= -0.2:
                return "negative", round(compound, 3)
            return "neutral", round(compound, 3)

    def detect_emotion(self, text: str) -> EmotionLabel:
        lowered = text.lower()
        emotion_terms = {
            "joy": {"love", "great", "smooth", "helpful", "joy", "fire", "peak"},
            "anger": {"ruining", "terrible", "down", "frustrating", "annoying", "silent"},
            "sadness": {"slow", "lag", "crash", "drain"},
            "fear": {"outage", "issue", "fake", "hot"},
            "surprise": {"unreal", "surprisingly"},
        }
        for emotion, terms in emotion_terms.items():
            if any(term in lowered for term in terms):
                return emotion
        return "neutral"


@lru_cache
def get_sentiment_engine() -> SentimentEngine:
    return SentimentEngine()
