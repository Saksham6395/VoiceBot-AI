# 🎙️ VOICEBOT-AI

**An AI-powered voice assistant built using Python — it listens to you, understands you, talks back to you, and basically vibes like a tiny Jarvis.**

A complete **Speech → NLP → Speech** pipeline.

---

## 🧪 Try the Voice Assistant

Run this to start the bot:

```bash
python3 chatbot.py
```

Then speak normally — the bot listens 🎤 thinks 🧠 and responds 🔊 in real time!

Optimized & tested for **macOS**.

---

## 📁 Table of Contents

* [About the Project](#about-the-project)
* [Features](#features)
* [Tech Stack](#tech-stack)
* [Setup Guide](#setup-guide)
* [Project Structure](#project-structure)
* [Testing Guide](#testing-guide)
* [Author](#author)

---

## 🧠 About the Project

VoiceBot-AI is a lightweight but surprisingly powerful voice assistant built with Python.

It performs:

* 🎤 **Speech Recognition** (Google SR)
* 🧠 **NLP-based intent understanding (DialoGPT)**
* 📁 **Backend keyword lookup** (backend.json)
* 🔊 **Voice Output** using gTTS

**Flow:**

1. You speak → converted to text
2. Text goes to backend or DialoGPT
3. Response is spoken back to you

Perfect for **AI internship tasks**, **NLP demos**, or **voice-control prototypes**.

---

## 🎯 Features

| Feature            | Description                                                   |
| ------------------ | ------------------------------------------------------------- |
| 🎤 Speech Input    | Converts your voice into text using Google SR                 |
| 🔊 Voice Output    | Generates natural speech via Google TTS + macOS audio         |
| 🧠 Transformer NLP | Uses HuggingFace DialoGPT-medium for contextual conversations |
| 📁 Backend Memory  | Stores predefined keyword-based replies using backend.json    |
| 🔄 Chat Flow       | Maintains short conversation history                          |
| 🏃 Real-Time Chat  | Always listening + instant replies                            |
| 💻 macOS Supported | Fully compatible with macOS mic & speakers                    |

---

## 🛠️ Tech Stack

| Layer             | Tools Used                                |
| ----------------- | ----------------------------------------- |
| 🎤 Speech-to-Text | SpeechRecognition (Google Web Speech API) |
| 🔊 Text-to-Speech | gTTS + macOS `afplay`                     |
| 🧠 NLP Model      | HuggingFace Transformers, DialoGPT-medium |
| ⚙️ Runtime        | Python 3, PyTorch                         |
| 📁 Backend DB     | backend.json                              |
| 🛠️ Utilities     | OS, Time modules                          |

---

# 🚀 Setup Guide

Follow these steps to get your **VoiceBot-AI** running:

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/VoiceBot-AI.git
cd VoiceBot-AI
```

## 2️⃣ Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 4️⃣ Run the Assistant

```bash
python3 chatbot.py
```

You should hear:

> **"Hello! I am your voice assistant. How can I help you today?"**

If everything works → you're ready to build cool voice-powered stuff 🎤🤖

---

## 📂 Project Structure

```bash
VoiceBot-AI/
├── chatbot.py        # Main voice assistant (STT → NLP → TTS)
├── backend.json      # Keyword-based responses
├── requirements.txt  # Dependencies
├── training.py       # Placeholder for fine-tuning
└── README.md         # Documentation
```

---

# 🧪 Testing Guide

### ✔️ Speech Recognition Test

Say:

* "hello"
* "what is your name?"
* "who are you?"

### ✔️ Backend Response Test

Say keywords:

* "refund"
* "order"
* "help"

### ✔️ AI Model Test

Say:

* "tell me a joke"
* "how are you?"
* "what do you think about python?"

### ✔️ Exit Test

Say:

* "goodbye"
* "quit"
* "exit"

Bot should close smoothly.

---

## 🙌 Author

**Saksham Samarth**
SVNIT Surat — ECE
📱 Android Developer | 🤖 ML Enthusiast | ⚔️ Competitive Programmer
