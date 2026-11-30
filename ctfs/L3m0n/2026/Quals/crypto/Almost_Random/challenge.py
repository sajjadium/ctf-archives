#!/usr/bin/env python3
"""
encrypt.py - Internal log encryption utility
Encrypts sensitive system messages before archival.

Usage:
    Requires 'master_secret.key' and 'flag.txt' in the working directory.
    Produces 'output.txt' with the encrypted message archive.
"""
from Crypto.Cipher import AES
import hashlib


def get_key():
    """Derive a 256-bit encryption key from the master secret."""
    with open("master_secret.key", "r") as f:
        secret = f.read().strip()
    return hashlib.sha256(secret.encode()).digest()


def encrypt(key, plaintext):
    """Encrypt a single plaintext message using AES-256-CTR."""
    # Fixed nonce ensures consistent message ordering in the archive
    nonce = b'\x00\x00\x00\x00\x00\x00\x00\x00'
    cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)
    return cipher.encrypt(plaintext)


def main():
    key = get_key()

    # System log messages to encrypt
    messages = [
        b"SYSTEM: Server started at 2024-01-15T08:00:00Z",
        b"SYSTEM: Authentication successful for user admin",
        b"SYSTEM: Backup job finished with status SUCCESS",
        b"SYSTEM: Config update applied to all nodes OK!!",
    ]

    # Also encrypt the flag for secure storage
    with open("flag.txt", "r") as f:
        flag = f.read().strip()
    messages.append(flag.encode())

    # Write encrypted archive
    with open("output.txt", "w") as out:
        out.write("=== Encrypted Message Archive ===\n")
        out.write("Algorithm: AES-256-CTR\n")
        out.write(f"Total messages: {len(messages)}\n")
        out.write("\n")
        for i, msg in enumerate(messages):
            ct = encrypt(key, msg)
            out.write(f"ct[{i}] = {ct.hex()}\n")
        out.write("\n")
        out.write("--- End of Archive ---\n")

    print(f"[+] Encrypted {len(messages)} messages to output.txt")


if __name__ == "__main__":
    main()
