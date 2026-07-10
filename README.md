
# Emotion Detector

A machine learning application that analyzes text input and predicts the underlying emotion(s) — such as **joy, anger, sadness, fear,** and **disgust** — along with the dominant emotion.

This project was built as part of a Coursera course on developing AI applications with Python and Flask, using IBM Watson NLP's Emotion Predict function.

## 🚀 Features

- Accepts text input and returns emotion scores (joy, anger, sadness, fear, disgust)
- Identifies the **dominant emotion** from the analyzed text
- Simple Flask web interface for real-time testing
- Includes error handling for blank/invalid input
- Unit tests to verify core functionality

## 🛠️ Tech Stack

- **Python 3**
- **Flask** – web framework for the application
- **IBM Watson NLP** – emotion detection engine
- **HTML/CSS** – front-end interface
- **unittest** – for automated testing


## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/DemonAashish/Emotion-Decetor.git
   cd Emotion-Decetor
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage

1. Run the Flask application:
   ```bash
   python server.py
   ```

2. Open your browser and go to:
   ```
   http://localhost:5000
   ```

3. Enter a sentence in the input box and click **Run Sentiment Analysis** (or similar) to see the emotion breakdown.

**Output:**
```
'anger': 0.002, 'disgust': 0.001, 'fear': 0.003, 'joy': 0.972, 'sadness': 0.004
Dominant Emotion: joy
```

## 🧪 Running Tests

```bash
python -m unittest test_emotion_detection.py
```

## 📄 License
