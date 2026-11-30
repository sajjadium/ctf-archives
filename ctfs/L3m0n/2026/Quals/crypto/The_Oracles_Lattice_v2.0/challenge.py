#!/usr/bin/env python3
import os
import secrets
import sys

try:
    with open("flag.txt", "rb") as f:
        FLAG = f.read().strip()
except FileNotFoundError:
    FLAG = b"L3m0n{00000000000000000000000000000000}"

FLAG = FLAG.ljust(256, b'_')

n = len(FLAG)
q = 65537

class XorShift32:
    def __init__(self, seed):
        self.state = seed & 0xFFFFFFFF
        if self.state == 0:
            self.state = 1
            
    def next(self):
        self.state ^= (self.state << 13) & 0xFFFFFFFF
        self.state ^= (self.state >> 17) & 0xFFFFFFFF
        self.state ^= (self.state << 5) & 0xFFFFFFFF
        return self.state
        
    def randint(self, a, b):
        return a + (self.next() % (b - a + 1))

class Oracle:
    def __init__(self):
        self.secret = list(FLAG)
        self.seed = int.from_bytes(os.urandom(4), 'big') & 0x3FFFFFFF
        self.noise_gen = XorShift32(self.seed)
        
    def get_sample(self):
        a = [secrets.randbelow(q) for _ in range(n)]
        e = self.noise_gen.randint(-100, 100)
        b = (sum(x * y for x, y in zip(a, self.secret)) + e) % q
        return a, b

def main():
    sys.stdout.reconfigure(line_buffering=True)
    print("=========================================================")
    print("  WELCOME TO THE POST-QUANTUM SECURE VAULT (v2.0-ULTRA)  ")
    print("=========================================================")
    print("Our new Learning With Errors (LWE) cryptosystem is ")
    print("mathematically proven to be secure against quantum computers!")
    print(f"Modulus q = {q}, Dimension n = {n}")
    
    oracle = Oracle()
    
    while True:
        print("\nOptions:")
        print("1. Get a sample (a, b)")
        print("2. Exit")
        try:
            choice = input("> ").strip()
        except EOFError:
            break
            
        if choice == '1':
            a, b = oracle.get_sample()
            print(f"a = {a}")
            print(f"b = {b}")
        else:
            print("Goodbye.")
            break

if __name__ == "__main__":
    main()
