"""续期倒计时（EUserv 等合同）。"""
from datetime import date
def days_left(expiry, today=None):
    today=today or date.today()
    if isinstance(expiry,str): expiry=date.fromisoformat(expiry)
    return (expiry-today).days
def due_reminders(items, remind_days, today=None):
    out=[]
    for it in items:
        d=days_left(it["expiry"],today)
        if d in remind_days or d<0: out.append({**it,"days_left":d})
    return out
