import firebase_admin
from firebase_admin import credentials, firestore
import os
from dotenv import load_dotenv

load_dotenv()

try:
    firebase_admin.get_app()
except ValueError:
    cred = credentials.Certificate("firebase-service-acc.json")
    firebase_admin.initialize_app(cred)

db = firestore.client()
N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL")
