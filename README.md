# Text Emotion Detector

Paste a sentence or paragraph — AI predicts the **tone and emotions** in your text.

Detects 28 emotions (joy, sadness, anger, excitement, gratitude, fear, neutral, and more) using [GoEmotions](https://huggingface.co/SamLowe/roberta-base-go_emotions). Long paragraphs are split into parts and scores are combined for an overall tone.

## Isolated install (only this folder)

Packages install into `emotion-detector/.venv/` only — not your system Python.

```bash
cd ~/emotion-detector
./setup.sh
```

## Use it

**Web UI**

```bash
./run.sh
```

**Command line**

```bash
./run.sh "I am so excited about this project!"

./run.sh -f my-paragraph.txt
```

**Python**

```python
from emotion_detector import EmotionDetector

print(EmotionDetector().analyze("Today was rough but I'm grateful.").summary())
```

## Remove everything

Delete `~/emotion-detector` (or only `.venv` to drop installed packages).
