import os
import firebase_admin
from firebase_admin import credentials, firestore
from pyrebase import pyrebase
from groq import Groq
import gradio as gr
import json

# APITemplate Config - Free Tier
try:
    PDF_API_KEY = os.environ.get("PDF_API_KEY", "your_pdf_api_key_here")
    if PDF_API_KEY == "your_pdf_api_key_here":
        print("⚠️ PDF_API_KEY not set. PDF generation may not work.")
except:
    PDF_API_KEY = "your_pdf_api_key_here"
    print("⚠️ PDF_API_KEY not set. PDF generation may not work.")

template_id = "db277b23f34421f2"

# Groq client Config - ✅ APKI KEY DAL DI
try:
    GROQ_API_KEY = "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"  # Directly API key dali
    client = Groq(api_key=GROQ_API_KEY)
    print("✅ Groq API configured successfully!")
except Exception as e:
    raise gr.Error(f"Groq API configuration failed: {e}")

# Firebase Config - Free Spark Plan
try:
    PYREBASE_API_KEY = os.environ.get("PYREBASE_API_KEY", "AIzaSyBxXxXxXxXxXxXxXxXxXxXxXxXxXx")
    if PYREBASE_API_KEY == "AIzaSyBxXxXxXxXxXxXxXxXxXxXxXxXxXx":
        print("⚠️ PYREBASE_API_KEY not set. Using default (will fail if not correct).")
except:
    PYREBASE_API_KEY = "AIzaSyBxXxXxXxXxXxXxXxXxXxXxXxXxXx"

firebaseConfig = {
    "apiKey": PYREBASE_API_KEY,
    "authDomain": "ai-medical-chatbot-e33f2.firebaseapp.com",
    "projectId": "ai-medical-chatbot-e33f2",
    "storageBucket": "ai-medical-chatbot-e33f2.firebasestorage.app",
    "messagingSenderId": "421207447431",
    "appId": "1:421207447431:web:87a7c6b8c31853a5596522",
    "databaseURL": ""
}

try:
    firebase = pyrebase.initialize_app(firebaseConfig)
    auth = firebase.auth()
    print("✅ Firebase Auth configured")
except Exception as e:
    print(f"⚠️ Firebase Auth config warning: {e}")
    auth = None

# Firebase_admin Config - Windows path ko fix kiya
try:
    # Pehle current directory mein check karo
    import os.path
    current_dir = os.path.dirname(os.path.abspath(__file__))
    service_account_path = os.path.join(current_dir, "serviceAccountKey.json")
    
    # Agar file current directory mein hai toh wahan se lo
    if os.path.exists(service_account_path):
        cred = credentials.Certificate(service_account_path)
    else:
        # Warna C drive se try karo
        cred = credentials.Certificate(r"C:\Users\adils\Downloads\serviceAccountKey.json")
    
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("✅ Firebase Admin configured")
    
except Exception as e:
    print(f"⚠️ Firebase Admin config warning: {e}")
    db = None

print("🚀 API Configuration Complete!")
print(f"📊 Groq API Key: {'✅ Set' if GROQ_API_KEY else '❌ Missing'}")
print(f"📊 Firebase API: {'✅ Set' if PYREBASE_API_KEY else '❌ Missing'}")
print(f"📊 PDF API: {'⚠️ Using default' if PDF_API_KEY == 'your_pdf_api_key_here' else '✅ Set'}")