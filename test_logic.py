import unittest
from app import create_app, db
from app.models import Employee, TimeLog
from app.service import TimeTrackingService

class TestTimeTracking(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:' # In-memory DB for testing
        db.create_all()

        # Create a test employee
        self.emp = Employee(
            first_name="Max", last_name="Mustermann",
            email="max@test.de", personnel_number=1,
            nfc_id="TEST-ID-001"
        )
        db.session.add(self.emp)
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_scan_unknown_tag(self):
        success, msg = TimeTrackingService.handle_scan("UNKNOWN-ID", "KOMMEN")
        self.assertFalse(success)
        self.assertIn("Unbekannter NFC-Tag", msg)

    def test_scan_known_tag(self):
        success, msg = TimeTrackingService.handle_scan("TEST-ID-001", "KOMMEN")
        self.assertTrue(success)
        self.assertIn("KOMMEN für Max Mustermann gebucht", msg)

        # Verify DB
        log = TimeLog.query.first()
        self.assertEqual(log.log_type, "KOMMEN")
        self.assertEqual(log.employee_id, self.emp.id)

    def test_auto_toggle(self):
        # Scan 1: Auto Kommen (since no logs)
        success, msg = TimeTrackingService.handle_scan("TEST-ID-001")
        self.assertTrue(success)
        self.assertEqual(TimeLog.query.count(), 1)
        self.assertEqual(TimeLog.query.all()[-1].log_type, "KOMMEN")

        # Scan 2: Auto Gehen
        success, msg = TimeTrackingService.handle_scan("TEST-ID-001")
        self.assertTrue(success)
        self.assertEqual(TimeLog.query.count(), 2)
        self.assertEqual(TimeLog.query.all()[-1].log_type, "GEHEN")

if __name__ == '__main__':
    unittest.main()
