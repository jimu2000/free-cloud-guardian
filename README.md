# 白嫖云管家 Free Cloud Guardian

当前版本 v0.1.0

联系邮箱（Muse 邮件助手）：[rrn@muse.ai](mailto:rrn@muse.ai)

一个面板管住所有免费/白嫖资源：到期、额度、账单、续期全自动盯，Bark + Telegram 双推。

## 功能
- OCI 额度/账单只读（A1/E2/启动盘/本月费用）
- 续期倒计时（EUserv 等合同）
- 收信邮箱随机地址与验证码识别
- 通用到期提醒（域名/证书/试用/邀请窗口）

## 快速开始
1. 复制 `config.example.py` 为 `config.py`，改顶端配置区（占位符换成自己的）。
2. `python3 -m guardian.app` 启动面板。
3. `python3 -m unittest discover -s tests` 跑测试。

频道：白嫖云实验室 Free Cloud Lab。姊妹项目 M.Bot Oracle管理面板。

## 📜 许可证与著作权

本项目采用 [MIT License](LICENSE)：欢迎克隆、部署、修改与再分发使用；**须保留著作权声明**——再分发时须在副本或重要部分中保留 `Copyright (c) 2026 jimu2000` 与 MIT 许可声明，不得删除或冒充原作者。
