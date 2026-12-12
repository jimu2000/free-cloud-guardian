"""Bark + Telegram 双推。"""
import json, urllib.request

def send_bark(key, title, body, server="https://api.day.app"):
    if not key or key.startswith("YOUR_"): return False
    req=urllib.request.Request(f"{server}/{key}/{title}/{body}", method="GET")
    with urllib.request.urlopen(req, timeout=10) as r: return r.status==200

def send_tg(token, chat_id, text):
    if not token or token.startswith("YOUR_"): return False
    data=json.dumps({"chat_id":chat_id,"text":text}).encode()
    req=urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage",data=data,headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req, timeout=10) as r: return r.status==200

def notify(cfg, title, body):
    return {"bark": send_bark(cfg.get("BARK_KEY",""),title,body,cfg.get("BARK_SERVER","https://api.day.app")),
            "tg": send_tg(cfg.get("TG_BOT_TOKEN",""),cfg.get("TG_CHAT_ID",""),f"{title}\n{body}")}
