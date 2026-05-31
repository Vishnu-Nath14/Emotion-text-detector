"""Text emotion detection."""

from __future__ import annotations

from dataclasses import dataclass

from emotion_detector.text_analyzer import EmotionScore, TextEmotionAnalyzer


@dataclass
class DetectionResult:
    primary: EmotionScore
    all_scores: list[EmotionScore]
    tone: str = ""

    def summary(self) -> str:
        lines = [
            f"Overall tone / emotion: {self.primary.label} ({self.primary.score:.1%})",
            "",
            "Top emotions detected:",
        ]
        for e in self.all_scores:
            lines.append(f"  • {e.label}: {e.score:.1%}")
        return "\n".join(lines)


class EmotionDetector:
    """Detect emotions and tone in text (paragraphs supported)."""

    def __init__(self) -> None:
        self._analyzer: TextEmotionAnalyzer | None = None

    @property
    def analyzer(self) -> TextEmotionAnalyzer:
        if self._analyzer is None:
            self._analyzer = TextEmotionAnalyzer()
        return self._analyzer

    def analyze(self, text: str) -> DetectionResult:
        scores = self.analyzer.analyze(text)
        return DetectionResult(
            primary=scores[0],
            all_scores=scores,
            tone=scores[0].label,
        )
