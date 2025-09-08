from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(30), nullable=True)  # caregiver phone optional

class PillSchedule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    medicine = db.Column(db.String(200), nullable=False)
    time = db.Column(db.String(5), nullable=False)  # HH:MM
    taken = db.Column(db.Boolean, default=False)
    last_reminded = db.Column(db.DateTime, nullable=True)

    user = db.relationship('User', backref='schedules')

class PillLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    schedule_id = db.Column(db.Integer, db.ForeignKey('pill_schedule.id'), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    action = db.Column(db.String(50))  # 'taken' or 'missed'

    schedule = db.relationship('PillSchedule', backref='logs')
