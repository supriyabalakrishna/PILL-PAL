from flask import Flask, request, jsonify
from datetime import datetime
import os

from models import db, User, PillSchedule, PillLog
from voice_assistant import respond_to_query
from notifications import send_caregiver_sms, schedule_missed_check

DB_PATH = os.path.join(os.path.dirname(__file__), 'pillpal.db')

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{DB_PATH}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route('/ping')
    def ping():
        return "pong"

    @app.route('/user', methods=['POST'])
    def add_user():
        data = request.json or {}
        name = data.get('name')
        phone = data.get('phone')
        if not name:
            return jsonify({'error': 'name required'}), 400
        user = User(name=name, phone=phone)
        db.session.add(user)
        db.session.commit()
        return jsonify({'id': user.id, 'name': user.name})

    @app.route('/schedule', methods=['POST'])
    def add_schedule():
        data = request.json or {}
        user_id = data.get('user_id')
        medicine = data.get('medicine')
        time = data.get('time')  # 'HH:MM'
        if not (user_id and medicine and time):
            return jsonify({'error': 'user_id, medicine, time required'}), 400
        s = PillSchedule(user_id=user_id, medicine=medicine, time=time)
        db.session.add(s)
        db.session.commit()
        schedule_missed_check(app, s.id, delay_minutes=10)
        return jsonify({'message': 'schedule added', 'id': s.id})

    @app.route('/reminders/<int:user_id>', methods=['GET'])
    def reminders(user_id):
        now = datetime.now().strftime('%H:%M')
        items = PillSchedule.query.filter_by(user_id=user_id, time=now, taken=False).all()
        out = []
        for it in items:
            out.append({'id': it.id, 'medicine': it.medicine, 'time': it.time})
            it.last_reminded = datetime.utcnow()
        db.session.commit()
        return jsonify(out)

    @app.route('/mark_taken/<int:schedule_id>', methods=['POST'])
    def mark_taken(schedule_id):
        s = PillSchedule.query.get(schedule_id)
        if not s:
            return jsonify({'error': 'not found'}), 404
        s.taken = True
        log = PillLog(schedule_id=s.id, action='taken')
        db.session.add(log)
        db.session.commit()
        # Optionally notify caregiver (demo)
        if s.user and s.user.phone:
            send_caregiver_sms(s.user.phone, f"{s.user.name} marked {s.medicine} as taken.")
        return jsonify({'message': 'marked taken'})

    @app.route('/voice', methods=['POST'])
    def voice():
        data = request.json or {}
        query = data.get('query', '')
        user_name = data.get('user_name', 'Grandma')
        reply = respond_to_query(query, user_name=user_name)
        return jsonify({'reply': reply})

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
