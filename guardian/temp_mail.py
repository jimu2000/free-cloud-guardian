"""收信邮箱接入骨架（cloudflare_temp_email Worker）。"""
import re, secrets, string
# 优先抓验证码语境附近的数字，避免误抓年份/订单号
_CTX_RE = re.compile(r"(?:验证码|code|otp|verification)[^\d]{0,20}(\d{4,8})\b", re.I)
_CODE_RE = re.compile(r"\b(\d{4,8})\b")
_DOMAIN_RE = re.compile(r"^(?=.{1,253}$)([a-z0-9-]+\.)+[a-z]{2,}$", re.I)

def extract_code(text):
    text = text or ""
    m = _CTX_RE.search(text)
    if m:
        return m.group(1)
    for m in _CODE_RE.finditer(text):
        v = m.group(1)
        if len(v) == 4 and 1900 <= int(v) <= 2099:
            continue  # 年份不是验证码
        return v
    return None

def random_address(domain, prefix="user"):
    domain = str(domain).strip().lower().lstrip("@")
    if not _DOMAIN_RE.match(domain):
        raise ValueError(f"invalid domain: {domain!r}")
    prefix = re.sub(r"[^a-z0-9._-]", "", str(prefix).lower()) or "user"
    suffix = "".join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(6))
    return f"{prefix}{suffix}@{domain}"
