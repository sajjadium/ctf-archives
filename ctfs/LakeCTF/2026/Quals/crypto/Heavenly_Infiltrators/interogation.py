#!/usr/bin/python3
from os import urandom
seed = int.from_bytes(urandom(16))
from Crypto.Util.number import getPrime, isPrime, bytes_to_long
nx  = lambda s=[seed]: s.__setitem__(0, (6364136223846793005*s[0]+1442695040888963407) % 2**64) or s[0]
rb  = lambda k: b"".join((nx() >> 32).to_bytes(4, "big") for _ in range(-(-k // 4)))[:k]
npr = lambda x: next(i for i in range(x | 1, 2*x, 2) if isPrime(i))
t = 1 << 254
suspects = []
for _ in range(40):
    p = getPrime(128, rb)
    suspects.append((p * npr(t // p),getPrime(128)))
    t = t * (165 + (nx() >> 60) % 5) // 160

import random
evil = random.sample(list(enumerate(suspects)), k=25)
print(f"a good little rat doesnt need to snitch on himself: \n{evil.pop()}")
for num, (secret, line) in enumerate(evil):
  n, e = line
  for _ in range(160):
    print(pow(bytes_to_long(random.randbytes(256)), e, n))
  if int(input("who's the rat?\n")) != secret:
    print("liar!"); exit()
try:
  from secret import flag
  print(flag)
except:
  print("congrats! now do it live")
