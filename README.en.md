# Free Cloud Guardian

## 📺 YouTube 视频教程 / Video Tutorials

- [白嫖云实验室 Free Cloud Lab（中英教程 / Tutorials）](https://www.youtube.com/@FreeCloudLab)



Current version v0.1.0

One panel for all your free cloud resources: expiry, quota, billing and renewals, with Bark + Telegram alerts.

## Features
- OCI quota/billing read-only (A1/E2/boot volume/monthly cost)
- Renewal countdown (EUserv and similar contracts)
- Temp-mail random addresses and verification-code extraction
- Generic expiry reminders (domains/certs/trials/invite windows)

## Quick start
1. Copy `config.example.py` to `config.py` and edit the config block at the top.
2. Run `python3 -m guardian.app`.
3. Run `python3 -m unittest discover -s tests`.
