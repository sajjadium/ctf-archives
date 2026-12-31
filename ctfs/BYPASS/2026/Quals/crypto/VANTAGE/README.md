Author: devjr
VANTAGE is our new in-house 128-bit block cipher: an 8-bit S-box for confusion, a GF(2^8) MDS diffusion layer, and a 10-round key schedule. We intercepted a single message; its 16-byte ASCII header ("vantage-markets:") is public. Recover the rest. Files: cipher.py (the spec) and output.txt (nonce + ciphertext).

Flag format: BYPASS_CTF{...}
