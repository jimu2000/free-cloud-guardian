"""续期倒计时（EUserv 等合同）。"""
from datetime import date, datetime

def _parse(expiry):
    if isinstance(expiry, datetime):
        return expiry.date()
    if isinstance(expiry, date):
        return expiry
    return date.fromisoformat(str(expiry).strip()[:10])

def days_left(expiry, today=None):
    today = _parse(today) if today else date.today()
    return (_parse(expiry) - today).days

def due_reminders(items, remind_days, today=None):
    """到期窗口内都提醒（<=最大提醒天数），漏跑一天不漏报；坏数据跳过不崩。"""
    days = sorted({int(d) for d in (remind_days or []) if int(d) >= 0}, reverse=True)
    window = days[0] if days else 0
    out = []
    for it in items or []:
        if not isinstance(it, dict) or not it.get("expiry"):
            continue
        try:
            d = days_left(it["expiry"], today)
        except (ValueError, TypeError):
            continue
        if d < 0 or d <= window:
            out.append({**it, "days_left": d, "overdue": d < 0})
    return sorted(out, key=lambda x: x["days_left"])
