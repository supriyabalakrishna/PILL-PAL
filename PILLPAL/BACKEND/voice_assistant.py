# Minimal voice assistant module (demo/mock).
# Accepts a text query and returns a text reply.
# In production, hook STT -> text and TTS -> speak reply.

from datetime import datetime
from models import PillSchedule, PillLog

def respond_to_query(query, user_name='Grandma'):
    q = (query or "").lower().strip()
    now_hm = datetime.now().strftime('%H:%M')

    # Ask what to take now
    if any(word in q for word in ['what', 'which', 'now', 'what pill']):
        schedules = PillSchedule.query.filter_by(time=now_hm, taken=False).all()
        if schedules:
            meds = ', '.join([s.medicine for s in schedules])
            return f"{user_name}, it's time for: {meds}."
        else:
            return "No pills scheduled for right now."

    # Ask if they took a pill
    if any(phrase in q for phrase in ['did i take', 'did i']):
        # Check most recent taken log for that user (simple demo)
        schedules = PillSchedule.query.filter_by(user_id=1).all()
        for s in schedules:
            for log in s.logs:
                if log.action == 'taken':
                    return f"Yes, you took {s.medicine} at {log.timestamp.strftime('%H:%M')}."
        return "I don't see a recorded pill taken."

    if 'help' in q:
        return "You can ask: 'What pill now?' or 'Did I take my pill?'"

    return "Sorry, I didn't understand. Try: 'What pill now?'"
