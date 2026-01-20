from app import db
from datetime import datetime

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(64), nullable=False)
    last_name = db.Column(db.String(64), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    personnel_number = db.Column(db.Integer, unique=True, nullable=False)
    nfc_id = db.Column(db.String(64), unique=True, nullable=True)
    is_40_hours = db.Column(db.Boolean, default=True)
    is_41_hours = db.Column(db.Boolean, default=False)

    time_logs = db.relationship('TimeLog', backref='employee', lazy='dynamic')
    absences = db.relationship('Absence', backref='employee', lazy='dynamic')

    def __repr__(self):
        return f'<Employee {self.last_name}, {self.first_name}>'

class TimeLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)
    log_type = db.Column(db.String(20), nullable=False)  # KOMMEN, GEHEN, PAUSE_START, PAUSE_ENDE, DIENSTREISE_START, DIENSTREISE_ENDE
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)

    def __repr__(self):
        return f'<TimeLog {self.log_type} at {self.timestamp}>'

class Absence(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    absence_type = db.Column(db.String(50), nullable=False) # Urlaub, Krankheit, Lehrgang, Übung
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey('employee.id'), nullable=False)

    def __repr__(self):
        return f'<Absence {self.absence_type} {self.start_date} to {self.end_date}>'
