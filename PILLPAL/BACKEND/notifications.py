# Simple notification helpers (demo).
# Replace print with real APIs (Twilio / FCM) in production.

from datetime import datetime

def send_caregiver_sms(phone, message):
    # Demo: print instead of sending SMS
    print(f"[SMS to {phone}] {message}")

def schedule_missed_check(app, schedule_id, delay_minutes=10):
    # Demo: print intended behavior. In production use APScheduler/Celery.
    print(f"(demo) Will check schedule {schedule_id} after {delay_minutes} minutes")
