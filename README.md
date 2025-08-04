# Sign-to-Speech Converter 🤟🗣️

A real-time sign language recognition system that detects hand gestures using a webcam and converts them into speech using `pyttsx3`.

## 📦 Features

- Real-time webcam-based hand gesture detection
- Trained with custom sign gestures like "Hi", "Hello", "Thanks", etc.
- Converts recognized signs to spoken words
- Built using MediaPipe, TensorFlow, OpenCV, and pyttsx3

## 🧠 Model

- Input: 21 hand landmarks over 30 frames
- Output: 10 custom gestures
- Model: Trained using a sequential LSTM model

## 🚀 How to Run

```bash
git clone https://github.com/22A91A61E1/sign-to-speech-converter.git
cd sign-to-speech-converter
pip install -r requirements.txt
python app.py
