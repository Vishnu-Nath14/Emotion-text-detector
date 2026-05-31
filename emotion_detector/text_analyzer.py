"""Text emotion and tone classification using GoEmotions (28 labels)."""

from __future__ import annotations

import re
from dataclasses import dataclass

from transformers import pipeline

GO_EMOTIONS_MODEL = "SamLowe/roberta-base-go_emotions"
TOP_K = 5
MAX_CHARS_PER_CHUNK = 400


@dataclass(frozen=True)
class EmotionScore:
    label: str
    score: float


class TextEmotionAnalyzer:
    """Predicts emotions / tone in paragraphs and short text."""

    def __init__(self, model_id: str = GO_EMOTIONS_MODEL) -> None:
        self._pipe = pipeline(
            "text-classification",
            model=model_id,
            top_k=TOP_K,
            device=-1,
        )

    def analyze(self, text: str) -> list[EmotionScore]:
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        chunks = self._chunks(text.strip())
        if len(chunks) == 1:
            return self._scores_for_chunk(chunks[0])

        return self._aggregate(self._scores_for_chunks(chunks))

    def primary(self, text: str) -> EmotionScore:
        return self.analyze(text)[0]

    def _chunks(self, text: str) -> list[str]:
        if len(text) <= MAX_CHARS_PER_CHUNK:
            return [text]

        sentences = re.split(r"(?<=[.!?])\s+", text)
        sentences = [s.strip() for s in sentences if s.strip()]
        if not sentences:
            return [text[:MAX_CHARS_PER_CHUNK]]

        chunks: list[str] = []
        current = ""
        for sentence in sentences:
            if len(sentence) > MAX_CHARS_PER_CHUNK:
                if current:
                    chunks.append(current.strip())
                    current = ""
                chunks.append(sentence[:MAX_CHARS_PER_CHUNK])
                continue

            candidate = f"{current} {sentence}".strip() if current else sentence
            if len(candidate) <= MAX_CHARS_PER_CHUNK:
                current = candidate
            else:
                if current:
                    chunks.append(current)
                current = sentence

        if current:
            chunks.append(current)
        return chunks or [text[:MAX_CHARS_PER_CHUNK]]

    def _scores_for_chunk(self, chunk: str) -> list[EmotionScore]:
        raw = self._pipe(chunk)[0]
        return [
            EmotionScore(label=item["label"], score=float(item["score"]))
            for item in raw
        ]

    def _scores_for_chunks(self, chunks: list[str]) -> list[list[EmotionScore]]:
        batch = self._pipe(chunks)
        results: list[list[EmotionScore]] = []
        for raw in batch:
            results.append(
                [
                    EmotionScore(label=item["label"], score=float(item["score"]))
                    for item in raw
                ]
            )
        return results

    def _aggregate(self, per_chunk: list[list[EmotionScore]]) -> list[EmotionScore]:
        totals: dict[str, list[float]] = {}
        for chunk_scores in per_chunk:
            for item in chunk_scores:
                totals.setdefault(item.label, []).append(item.score)

        averaged = [
            EmotionScore(label=label, score=sum(scores) / len(scores))
            for label, scores in totals.items()
        ]
        averaged.sort(key=lambda x: x.score, reverse=True)
        return averaged[:TOP_K]
