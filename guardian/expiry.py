"""通用到期提醒：域名/证书/试用/邀请窗口。"""
from .renewal import due_reminders
KINDS=("domain","cert","trial","invite","contract")
def check(items, remind_days, today=None):
    return due_reminders([i for i in items if i.get("kind") in KINDS], remind_days, today)
