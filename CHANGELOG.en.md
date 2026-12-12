# Changelog

## v0.2.0
- Security: per-segment URL quoting for Bark (CJK/spaces/slashes no longer break it, no path injection); Bark server must be https (localhost excepted) to block SSRF via config; one channel failing no longer kills the other.
- Features: expiry reminders are window-based (remind when days left <= max remind day, a missed cron day no longer misses the alert; caller dedupes); bad dates/missing fields are skipped; verification codes prefer context matches and ignore years; random-address domain validation.
- Panel: /health, 404 for unknown paths, security headers; bind host/port via GUARDIAN_HOST/GUARDIAN_PORT, still localhost by default.
- Tests 6 -> 11.

## v0.1.0
- Initial skeleton: four integrations, Bark+TG alerts, bilingual README, tests.
