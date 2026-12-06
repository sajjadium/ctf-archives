from Crypto.Util.number import getPrime, isPrime
from random import getrandbits
from buddha import flag

b = 2**9
p, q, e = getPrime(b), getPrime(b), getPrime(b)
n = p*q

with open("scriptures.scroll", "w") as f:
  f.write(f"{ n }\n{ e }\n{ pow(int.from_bytes(flag), e, n) }")
  for _ in range(2**12):
    while not isPrime(pp:=p+getrandbits(b//3)): pass
    while not isPrime(qp:=q+getrandbits(b//3)): pass
    f.write(f"{pp*qp}\n")