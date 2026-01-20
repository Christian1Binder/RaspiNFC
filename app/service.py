from datetime import datetime
from app import db
from app.models import Employee, TimeLog

class TimeTrackingService:
    @staticmethod
    def handle_scan(nfc_id, action_type=None):
        """
        Handles an NFC scan event.
        :param nfc_id: The scanned NFC ID.
        :param action_type: Explicit action type (optional). If None, could toggle or infer.
                            Types: KOMMEN, GEHEN, PAUSE_START, PAUSE_ENDE, DIENSTREISE_START, DIENSTREISE_ENDE
        :return: (Success Bool, Message String)
        """
        employee = Employee.query.filter_by(nfc_id=nfc_id).first()
        if not employee:
            return False, "Unbekannter NFC-Tag."

        # If action_type is provided, use it.
        # Otherwise, try to infer the next logical step (Toggle).
        # For this simplified version, let's assume the terminal sends the action.

        if not action_type:
            # Simple toggle logic based on last log
            last_log = employee.time_logs.order_by(TimeLog.timestamp.desc()).first()
            if not last_log or last_log.log_type in ['GEHEN', 'PAUSE_ENDE', 'DIENSTREISE_ENDE']:
                action_type = 'KOMMEN'
            elif last_log.log_type == 'KOMMEN':
                action_type = 'GEHEN'
            else:
                # If currently in PAUSE or TRIP, assume we are coming back or ending it?
                # This can be ambiguous without user input.
                return False, "Aktion nicht eindeutig. Bitte am Terminal wählen."

        # Record the log
        new_log = TimeLog(
            log_type=action_type,
            employee=employee,
            timestamp=datetime.utcnow()
        )
        db.session.add(new_log)
        db.session.commit()

        return True, f"{action_type} für {employee.first_name} {employee.last_name} gebucht."
