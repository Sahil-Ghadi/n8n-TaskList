import requests
from config import N8N_WEBHOOK_URL

def send_email_via_n8n(to: str, subject: str, message: str):
    if not N8N_WEBHOOK_URL:
        print("⚠️ N8N_WEBHOOK_URL not configured.")
        return {"status": "error", "message": "Webhook URL missing"}

    payload = {"to": to, "subject": subject, "message": message}
    try:
        response = requests.post(N8N_WEBHOOK_URL, json=payload)
        response.raise_for_status()
        print("✅ Email workflow triggered successfully!")
        return {"status": "success"}
    except requests.exceptions.RequestException as e:
        print("❌ Error triggering n8n:", e)
        return {"status": "error", "message": str(e)}
