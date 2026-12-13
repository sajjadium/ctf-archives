#!/usr/bin/env python3
import json, hashlib, secrets
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)

def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
    if P == Q: l = 3 * P[0] * P[0] * pow(2 * P[1], -1, p) % p
    else:      l = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (l * l - P[0] - Q[0]) % p
    return (x, (l * (P[0] - x) - P[1]) % p)

def mul(k, P):
    R = None
    while k:
        if k & 1: R = add(R, P)
        P = add(P, P); k >>= 1
    return R

def H(m): return int.from_bytes(hashlib.sha256(m).digest(), 'big')

def sign(d, k, m):
    r = mul(k, G)[0] % n
    s = pow(k, -1, n) * (H(m) + r * d) % n
    return r, s

class Signer:
    def __init__(self):
        self.d = secrets.randbelow(n - 1) + 1
        self.a, self.b = secrets.randbelow(n), secrets.randbelow(n)
        self.k = secrets.randbelow(n - 1) + 1
    def sign(self, m):
        self.k = (self.a * self.k + self.b) % n
        return sign(self.d, self.k, m)

if __name__ == "__main__":
    flag = open("flag.txt", "rb").read().strip()
    S = Signer()
    sigs = []
    for i in range(4):
        m = f"tranzactie #{i}: da si tu baiatu {6 + i} lei".encode()
        r, s = S.sign(m)
        sigs.append({"msg": m.decode(), "r": hex(r), "s": hex(s)})
    key = hashlib.sha256(str(S.d).encode()).digest()
    iv = secrets.token_bytes(16)
    ct = AES.new(key, AES.MODE_CBC, iv).encrypt(pad(flag, 16))
    Q = mul(S.d, G)
    json.dump({"curve": "secp256k1", "pubkey": [hex(Q[0]), hex(Q[1])],
               "signatures": sigs, "iv": iv.hex(), "ciphertext": ct.hex()},
              open("output.json", "w"), indent=2)