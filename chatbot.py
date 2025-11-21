import speech_recognition as sr
from gtts import gTTS
import simpleaudio as sa
import os
import json
import time
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import requests

BACKEND_FILE = 'backend.json' 
MODEL_NAME = 'microsoft/DialoGPT-medium' 

def load_backend():
    try:
        with open(BACKEND_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return {}

backend = load_backend()

recognizer = sr.Recognizer()

# === Initialize Transformer model ===
print('Loading model (this may take a few seconds)...')
try:
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
    if torch.cuda.is_available():
        model = model.to('cuda')
        print('Using GPU for inference')
except Exception as e:
    print('Error loading model:', e)
    print('Make sure you have internet to download model or pre-downloaded weights.')
    raise

def speak(text):
    print("Bot:", text)
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("voice.mp3")
        os.system("afplay voice.mp3")
        os.remove("voice.mp3")
    except Exception as e:
        print("TTS error:", e)

def listen(timeout=5, phrase_time_limit=8):
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print('Listening...')
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
    try:
        text = recognizer.recognize_google(audio)
        print('You said:', text)
        return text.lower()
    except sr.WaitTimeoutError:
        print('No speech detected (timeout)')
        return ''
    except sr.UnknownValueError:
        print('Could not understand audio')
        return ''
    except Exception as e:
        print('STT error:', e)
        return ''

def check_backend(user_input):
    for key in backend.keys():
        if key in user_input:
            return backend[key]
    return None

chat_history_ids = None
max_history = 6

def generate_response(user_input):
    global chat_history_ids
    new_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors='pt')
    if torch.cuda.is_available():
        new_input_ids = new_input_ids.to('cuda')
    # append to chat history
    if chat_history_ids is not None:
        bot_input_ids = torch.cat([chat_history_ids, new_input_ids], dim=-1)
    else:
        bot_input_ids = new_input_ids
    # generate
    chat_history_ids = model.generate(bot_input_ids, max_length=1000, pad_token_id=tokenizer.eos_token_id, do_sample=True, top_k=50)
    # decode only the newly generated tokens
    response = tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
    return response


def start_chat():
    speak('Hello! I am your voice assistant. How can I help you today?')
    time.sleep(0.3)
    while True:
        text = listen()
        if not text:
            continue
        if any(w in text for w in ['exit', 'quit', 'bye', 'goodbye']):
            speak('Goodbye!')
            break
        # Backend check first
        backend_reply = check_backend(text)
        if backend_reply:
            speak(backend_reply)
            continue
        # AI reply
        try:
            ai_reply = generate_response(text)
            speak(ai_reply)
        except Exception as e:
            print('AI error:', e)
            speak("Sorry, I couldn't process that.")

if __name__ == '__main__':
    start_chat()



print('Training script placeholder. Fine-tune with HuggingFace Trainer if needed.')

