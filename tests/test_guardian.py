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

class T2(unittest.TestCase):
    def test_due_window_missed_day(self):
        # 提醒日 [7,3,1]，剩 5 天（漏跑了 7 那天）也要报
        items=[{"name":"a","expiry":"2026-12-17"},{"name":"bad"},{"name":"bad2","expiry":"xx"}]
        r=due_reminders(items,[7,3,1],date(2026,12,12))
        self.assertEqual([x["name"] for x in r],["a"]); self.assertFalse(r[0]["overdue"])
    def test_due_overdue(self):
        r=due_reminders([{"name":"a","expiry":"2026-12-01"}],[7],date(2026,12,12))
        self.assertTrue(r[0]["overdue"])
    def test_code_context_and_year(self):
        self.assertEqual(extract_code("2026 年，验证码 482910"),"482910")
        self.assertIsNone(extract_code("year 2026 only"))
    def test_addr_bad_domain(self):
        with self.assertRaises(ValueError): random_address("not a domain")
    def test_bark_url_quoting_and_ssrf_guard(self):
        from guardian.notify import send_bark
        self.assertFalse(send_bark("k","t","b","http://169.254.169.254"))
        self.assertFalse(send_bark("YOUR_KEY","t","b"))
