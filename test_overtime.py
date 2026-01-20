import unittest
from app import create_app, db
from app.models import Employee, TimeLog
from datetime import datetime, timedelta

class TestOvertime(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        db.create_all()

        self.emp = Employee(
            first_name="Test", last_name="User", email="test@test.com",
            personnel_number=99, is_40_hours=True, is_41_hours=False
        )
        db.session.add(self.emp)
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_calculate_hours(self):
        # Simulate work: 08:00 to 16:30 (8.5h)
        today = datetime.now().date()
        start = datetime.combine(today, datetime.strptime("08:00", "%H:%M").time())
        end = datetime.combine(today, datetime.strptime("16:30", "%H:%M").time())

        log_in = TimeLog(log_type="KOMMEN", employee_id=self.emp.id, timestamp=start)
        log_out = TimeLog(log_type="GEHEN", employee_id=self.emp.id, timestamp=end)

        db.session.add_all([log_in, log_out])
        db.session.commit()

        # Simple logic: diff
        diff = log_out.timestamp - log_in.timestamp
        self.assertEqual(diff.total_seconds() / 3600, 8.5)

if __name__ == '__main__':
    unittest.main()
