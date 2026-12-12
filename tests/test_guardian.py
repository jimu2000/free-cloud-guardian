import unittest
from datetime import date
from guardian.renewal import days_left, due_reminders
from guardian.temp_mail import extract_code, random_address
from guardian.expiry import check
from guardian.notify import notify
class T(unittest.TestCase):
    def test_days(self): self.assertEqual(days_left("2026-12-19",date(2026,12,12)),7)
    def test_due(self):
        items=[{"name":"a","expiry":"2026-12-19"},{"name":"b","expiry":"2027-06-01"}]
        self.assertEqual(len(due_reminders(items,[7],date(2026,12,12))),1)
    def test_code(self): self.assertEqual(extract_code("code 123456 ok"),"123456")
    def test_addr(self): self.assertTrue(random_address("example.com").endswith("@example.com"))
    def test_expiry_kind(self):
        items=[{"name":"d","kind":"domain","expiry":"2026-12-13"},{"name":"x","kind":"other","expiry":"2026-12-13"}]
        self.assertEqual(len(check(items,[1],date(2026,12,12))),1)
    def test_notify_placeholder(self): self.assertEqual(notify({},"t","b"),{"bark":False,"tg":False})
if __name__=="__main__": unittest.main()
