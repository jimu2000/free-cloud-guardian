"""Bark + Telegram 双推。"""
import json, urllib.parse, urllib.request

def _is_placeholder(v):
    return not v or not isinstance(v, str) or v.startswith("YOUR_")

def _valid_server(server):
    """只允许 https（本机调试可 http://127.0.0.1 / localhost），防配置被改成内网 SSRF。"""
    try:
        u = urllib.parse.urlparse(server)
    except Exception:
        return False
    if u.scheme == "https" and u.netloc:
        return True
    return u.scheme == "http" and u.hostname in ("127.0.0.1", "localhost", "::1")

def send_bark(key, title, body, server="https://api.day.app"):
    if _is_placeholder(key) or not _valid_server(server):
        return False
    # 每段单独 quote：中文/空格/斜杠/问号不再打坏 URL，也防路径注入
    q = lambda s: urllib.parse.quote(str(s), safe="")
    url = f"{server.rstrip('/')}/{q(key)}/{q(title)}/{q(body)}"
    req = urllib.request.Request(url, method="GET")
    with urllib.request.urlopen(req, timeout=10) as r:
        return r.status == 200

def send_tg(token, chat_id, text):
    if _is_placeholder(token) or _is_placeholder(str(chat_id)):
        return False
    data = json.dumps({"chat_id": chat_id, "text": text}).encode()
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{urllib.parse.quote(token, safe=':')}/sendMessage",
        data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return r.status == 200

def notify(cfg, title, body):
    """单通道失败不拖垮另一通道。"""
    out = {}
    try:
        out["bark"] = send_bark(cfg.get("BARK_KEY", ""), title, body,
                                cfg.get("BARK_SERVER", "https://api.day.app"))
    except Exception:
        out["bark"] = False
    try:
        out["tg"] = send_tg(cfg.get("TG_BOT_TOKEN", ""), cfg.get("TG_CHAT_ID", ""),
                            f"{title}\n{body}")
    except Exception:
        out["tg"] = False
    return out
