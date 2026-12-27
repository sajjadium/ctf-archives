# notes (do NOT commit)

- [x] switch receipts to ECDSA, secp256k1 like the exchanges
- [x] nonces: 24 bytes from os.urandom. checked, urandom is the good one
- [ ] boss wants Ed25519?? why, ECDSA is literally fine
- [x] rotate the old signing key -> old_signing_key.json (revoked, keep for audits)
- [ ] recipe_vault.bin is AES-256-GCM, password is the first cookie we ever sold.
      ask Priya which one that was. was it oatmeal raisin?? nobody remembers
- [ ] signing_timings.csv: #1004 took way longer than the others. side channel??
      probably just the oven server being slow again
- [x] base64'd the staff discount code in the output so customers can't read it
- [ ] oven log keeps printing rng reseeds, does that affect signing? (no idea)
- [ ] read about "RFC 6979" someone mentioned, sounds optional
