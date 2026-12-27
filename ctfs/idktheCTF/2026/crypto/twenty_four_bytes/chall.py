import hashlib
import os
import secrets

FLAG = b"idk{n0nc3_r3us3_1s_th3_4nsw3r}"
STAFF_NOTE = "aWRrezNjZHNhXzFzX3VuYnIzNGs0YmwzX3QwZDR5fQ=="

p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)

RECEIPTS = [
    b"receipt #1001: classic chocolate chip x2",
    b"receipt #1002: brown butter pecan x1",
    b"receipt #1003: double dark cocoa x6",
    b"receipt #1004: oatmeal raisin x3",
    b"receipt #1005: matcha white chocolate x2",
    b"receipt #1006: red velvet crinkle x4",
    b"receipt #1007: lemon sugar sprinkle x1",
    b"receipt #1008: salted caramel snickerdoodle x12",
    b"receipt #1009: staff discount code idk{fr33_c00k13s_4_l1f3_1f_y0u_s1gn} x1",
]


def point_add(P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    if P[0] == Q[0] and (P[1] + Q[1]) % p == 0:
        return None
    if P == Q:
        lam = 3 * P[0] * P[0] * pow(2 * P[1], -1, p) % p
    else:
        lam = (Q[1] - P[1]) * pow(Q[0] - P[0], -1, p) % p
    x = (lam * lam - P[0] - Q[0]) % p
    return (x, (lam * (P[0] - x) - P[1]) % p)


def point_mul(k, P):
    R = None
    while k:
        if k & 1:
            R = point_add(R, P)
        P = point_add(P, P)
        k >>= 1
    return R


def h(msg):
    return int.from_bytes(hashlib.sha256(msg).digest(), "big") % n


def sign(d, msg):
    while True:
        k = int.from_bytes(os.urandom(24), "big")
        r = point_mul(k, G)[0] % n
        s = pow(k, -1, n) * (h(msg) + r * d) % n
        if r and s:
            return r, s


def verify(Q, msg, r, s):
    w = pow(s, -1, n)
    X = point_add(point_mul(h(msg) * w % n, G), point_mul(r * w % n, Q))
    return X is not None and X[0] % n == r


def encrypt(d, data):
    key = hashlib.sha256(d.to_bytes(32, "big")).digest()
    stream = hashlib.shake_256(key).digest(len(data))
    return bytes(a ^ b for a, b in zip(data, stream))


def challenge(flag=FLAG):
    d = secrets.randbelow(n - 1) + 1
    Q = point_mul(d, G)
    lines = [f"Q = {Q}"]
    for msg in RECEIPTS:
        r, s = sign(d, msg)
        lines.append(f"sig = ({msg!r}, {r}, {s})")
    lines.append(f"note = '{STAFF_NOTE}'")
    lines.append(f"ct = '{encrypt(d, flag).hex()}'")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(challenge(), end="")
