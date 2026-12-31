Author: devjr
An endpoint was beaconing out while an encrypted blob sat on disk. We captured the traffic and grabbed the blob. Work out what actually left the network — that traffic carries a 16-byte key — then open the blob with it.

dump.bin is a raw keystream XOR (no header). The keystream is SHA-256 in counter mode: for each 32-byte block i = 0,1,2,…, block_i = SHA-256(key + b"CTR" + i.to_bytes(4, "big")), concatenated.
