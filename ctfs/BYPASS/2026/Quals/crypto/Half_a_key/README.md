Jack Sparrow

A courier's keybox uses RSA-1024 to wrap a radio key. During a supply raid you recovered the public modulus, the public exponent, the wrapped (encrypted) key material, and a damaged copy of the private prime p --the top bits survived, the bottom bits did not.

You do not have the whole prime. You do not need the whole prime.

Factor the modulus, recover the key, and read what it protects.

Flag format: BYPASS_CTF{...}
