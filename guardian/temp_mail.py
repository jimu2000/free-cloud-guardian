"""收信邮箱接入骨架（cloudflare_temp_email Worker）。"""
import re
CODE_RE=re.compile(r"\b(\d{4,8})\b")
def extract_code(text):
    m=CODE_RE.search(text or ""); return m.group(1) if m else None
def random_address(domain, prefix="user"):
    import secrets,string
    suffix="".join(secrets.choice(string.ascii_lowercase+string.digits) for _ in range(6))
    return f"{prefix}{suffix}@{domain}"
