# PillPal - Quick Start (Hackathon prototype)

## Backend
1. cd backend
2. python -m venv venv
3. source venv/bin/activate   # Windows: venv\Scripts\activate
4. pip install -r requirements.txt
5. python app.py

The backend will create `pillpal.db` in backend/ and run on port 5000.

## Frontend (Expo)
1. cd frontend
2. npm install
3. Update API constant in App.js and VoiceButton.js to point to your backend (use local IP or ngrok)
4. npm start
5. Open the Expo app on your phone and scan the QR code (or run in emulator)

## Notes
- This prototype uses mocked voice logic via text endpoint `/voice`.
- For demo: use local polling (every 30s) to surface reminders quickly.
- To add real STT/TTS: integrate Google Speech-to-Text / Whisper and gTTS/Polly.
- For caregiver SMS: integrate Twilio or another SMS provider.
