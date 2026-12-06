import secrets
import random
import hashlib
from Crypto.Cipher import AES

def sha256(x):
	return hashlib.sha256(str(x).encode()).digest()

flag=open("flag.txt","rb").read()
flag+=b"\x00"*(16-(len(flag)%16))

q=65537
F = GF(q)
k=20
n=k*k*2

alpha=random.sample(list(F),k=n)
while True:
	beta=[F.random_element() for a in range(n)]
	if 0 in beta:
		continue
	break
assert(len(set(alpha))==len(alpha))

Crs = codes.GeneralizedReedSolomonCode(alpha, k,beta)

num=1
denom=5

samples=[]

for _ in range(10):
	c=Crs.random_element()
	error=[int(secrets.randbelow(denom)<num)*F.random_element() for i in range(n)]
	c=[a+b for (a,b) in zip(c,error)]
	samples.append(c)

F=open("output.py","w")
F.write(f"{samples=}\n")

G=Crs.generator_matrix()
G=G.echelon_form()

key=sha256(G)

cipher=AES.new(key,AES.MODE_ECB)

enc=cipher.encrypt(flag)

F.write(f"enc=bytes.fromhex('{enc.hex()}')\n")

F.close()


