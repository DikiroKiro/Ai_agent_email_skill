# 📧 Email IMAP Tutorial

> Tutorial akses email via IMAP pake Python `imaplib`.
> Based on skill `email-imap` dari Hermes Agent ecosystem.

## Quick Start

```python
import imaplib

mail = imaplib.IMAP4_SSL('imap.gmail.com')
mail.login('user@gmail.com', 'app_password')
mail.select('INBOX')
```

## Setup Gmail App Password

1. Enable 2-Step Verification: https://myaccount.google.com/signinoptions/two-step-verification
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Simpan dengan aman, jangan dishare

## Examples

- `basic_imap.py` — Koneksi dasar
- `fetch_otp.py` — Fetch OTP otomatis dari inbox

## Troubleshooting

| Error | Fix |
|-------|-----|
| "App Password blank" | 2FA belum aktif |
| "feature not available" | Pakai Python fallback (lihat `basic_imap.py`) |
| `ModuleNotFoundError` | `pip install imaplib` |
