"""Web UI for text emotion and tone detection."""

from __future__ import annotations

import gradio as gr

from emotion_detector.detector import EmotionDetector

detector = EmotionDetector()


def analyze_text(text: str) -> str:
    if not text or not text.strip():
        return "Paste a sentence or paragraph to analyze."
    return detector.analyze(text).summary()


def build_ui() -> gr.Blocks:
    with gr.Blocks(title="Text Emotion Detector", theme=gr.themes.Soft()) as app:
        gr.Markdown(
            """
# Text Emotion Detector

Paste a **sentence or paragraph** — the model predicts the **tone and emotions**
in your text (28 categories: joy, sadness, anger, excitement, neutral, and more).
Runs locally in this project folder only.
            """
        )
        text_in = gr.Textbox(
            label="Your text",
            placeholder="Write or paste your paragraph here...",
            lines=8,
        )
        btn = gr.Button("Analyze tone & emotions", variant="primary")
        text_out = gr.Textbox(label="Results", lines=10)

        btn.click(analyze_text, inputs=text_in, outputs=text_out)
        text_in.submit(analyze_text, inputs=text_in, outputs=text_out)

    return app


if __name__ == "__main__":
    build_ui().launch()
