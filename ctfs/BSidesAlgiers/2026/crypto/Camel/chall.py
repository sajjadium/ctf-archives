from Crypto.Util.number import bytes_to_long,getPrime
flag = b"shellmates{REDACTED}"
a = bytes_to_long(flag)
for _ in range(15):
	b = getPrime(256)
	c = getPrime(128)
	print(a*b+c)
