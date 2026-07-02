#!/usr/bin/env python3
"""
basic_imap.py — Basic IMAP connection example
Reads credentials from config.ini
"""
import imaplib
import configparser
import os


def load_config():
    """Load config from config.ini"""
    config = configparser.ConfigParser()
    
    # Try to read config
    if os.path.exists('config.ini'):
        config.read('config.ini')
    else:
        print("[-] config.ini not found! Run setup.sh first or copy from config.ini.example")
        exit(1)
    
    return config


def main():
    config = load_config()
    
    # Read from config
    IMAP_HOST = config['EMAIL']['imap_host']
    IMAP_PORT = int(config['EMAIL'].get('imap_port', 993))
    EMAIL = config['EMAIL']['email_address']
    APP_PASSWORD = config['EMAIL']['app_password']
    
    # Validate
    if EMAIL == 'your_email@gmail.com' or APP_PASSWORD == 'your_app_password_here':
        print("[-] ERROR: Please edit config.ini with your real credentials")
        print("   1. cp config.ini.example config.ini")
        print("   2. Edit config.ini dengan email & app password Anda")
        exit(1)
    
    try:
        print(f"[*] Connecting to {IMAP_HOST}:{IMAP_PORT}...")
        mail = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT)
        
        print(f"[*] Logging in as {EMAIL}...")
        mail.login(EMAIL, APP_PASSWORD)
        
        mail.select('INBOX')
        
        status, data = mail.search(None, 'ALL')
        mail_count = len(data[0].split())
        print(f"[+] Login berhasil! Total emails: {mail_count}")
        
        mail.logout()
        
    except imaplib.IMAP4.error as e:
        print(f"[-] IMAP Error: {e}")
        print("   Tip: Pastikan 2-Step Verification aktif dan menggunakan App Password")
    except Exception as e:
        print(f"[-] Error: {e}")


if __name__ == "__main__":
    main()
