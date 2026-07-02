#!/usr/bin/env python3
"""
fetch_otp.py — Fetch latest OTP from Gmail inbox
Supports config.ini for credentials
"""
import imaplib
import re
import email
import os
import configparser
from email.header import decode_header


def load_config():
    """Load config from config.ini"""
    config = configparser.ConfigParser()
    if os.path.exists('config.ini'):
        config.read('config.ini')
    return config


def fetch_latest_otp(sender_filter=None):
    """
    Fetch the latest 6-digit OTP from inbox
    
    Args:
        sender_filter: Optional email to filter by sender
    
    Returns:
        str or None: The OTP code or None if not found
    """
    config = load_config()
    
    # Read credentials from config
    IMAP_HOST = config['EMAIL']['imap_host']
    EMAIL = config['EMAIL']['email_address']
    APP_PASSWORD=config['EMAIL']['app_password']
    MAILBOX = config['OPTIONS'].get('mailbox', 'INBOX')
    FETCH_LIMIT = int(config['OPTIONS'].get('fetch_limit', 5))
    
    try:
        mail = imaplib.IMAP4_SSL(IMAP_HOST)
        mail.login(EMAIL, APP_PASSWORD)
        mail.select(MAILBOX)
        
        status, data = mail.search(None, 'ALL')
        mail_ids = data[0].split()
        
        for mail_id in reversed(mail_ids[-FETCH_LIMIT:]):
            status, msg_data = mail.fetch(mail_id, '(RFC822)')
            
            for response_part in msg_data:
                if isinstance(response_part, tuple):
                    msg = email.message_from_bytes(response_part[1])
                    
                    if sender_filter and sender_filter not in msg.get('From', ''):
                        continue
                    
                    body = ""
                    if msg.is_multipart():
                        for part in msg.walk():
                            content_type = part.get_content_type()
                            if content_type in ('text/plain', 'text/html'):
                                try:
                                    body = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                                    break
                                except:
                                    pass
                    else:
                        body = msg.get_payload(decode=True).decode('utf-8', errors='ignore') or ""
                    
                    match = re.search(r'\b\d{6}\b', body)
                    if match:
                        otp = match.group(0)
                        mail.logout()
                        return otp
        
        mail.logout()
        return None
        
    except Exception as e:
        print(f"[-] Error: {e}")
        return None


def main():
    config = load_config()
    EMAIL = config['EMAIL']['email_address']
    
    if EMAIL == 'your_email@gmail.com':
        print("[-] ERROR: Please edit config.ini with your real credentials")
        exit(1)
    
    print("[*] Fetching latest OTP...")
    otp = fetch_latest_otp()
    
    if otp:
        print(f"[+] OTP found: {otp}")
    else:
        print("[-] No OTP found in recent emails")


if __name__ == "__main__":
    main()
