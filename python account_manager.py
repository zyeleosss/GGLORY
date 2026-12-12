#!/usr/bin/env python3
"""Simple local account-list manager for accounts.txt.

This tool only reads and lists account entries. It does not connect to Free Fire,
submit credentials, validate passwords, or automate sign-in.

Supported line formats in accounts.txt:
    UID: PASSWORD
    UID|PASSWORD
    UID,PASSWORD
Blank lines and lines beginning with # are ignored.
"""

from pathlib import Path

ACCOUNTS_FILE = Path(__file__).with_name("accounts.txt")


def parse_line(line: str):
    for separator in ("|", ":", ","):
        if separator in line:
            uid, password = line.split(separator, 1)
            uid, password = uid.strip(), password.strip()
            if uid and password:
                return uid, password
    return None


def load_accounts():
    if not ACCOUNTS_FILE.exists():
        print(f"accounts.txt পাওয়া যায়নি: {ACCOUNTS_FILE}")
        print("এই Python ফাইলের একই ফোল্ডারে accounts.txt তৈরি করুন।")
        return []

    accounts = []
    for line_number, raw_line in enumerate(
        ACCOUNTS_FILE.read_text(encoding="utf-8-sig").splitlines(), start=1
    ):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parsed = parse_line(line)
        if parsed is None:
            print(f"লাইন {line_number} বাদ: UID/PASSWORD ফরম্যাট বোঝা যায়নি।")
            continue
        accounts.append(parsed)
    return accounts


def masked_uid(uid: str) -> str:
    if len(uid) <= 4:
        return "*" * len(uid)
    return uid[:2] + "*" * (len(uid) - 4) + uid[-2:]


def main():
    accounts = load_accounts()
    if not accounts:
        print("কোনো বৈধ account entry পাওয়া যায়নি।")
        return

    print(f"মোট account: {len(accounts)}")
    print("\nAccount তালিকা (Password দেখানো হবে না):")
    for index, (uid, _password) in enumerate(accounts, start=1):
        print(f"{index}. UID: {masked_uid(uid)}")

    print("\nএই টুল শুধু accounts.txt পড়তে ও তালিকা দেখাতে পারে।")
    print("লগইন করতে Free Fire-এর অফিসিয়াল অ্যাপ ব্যবহার করুন।")


if __name__ == "__main__":
    main()