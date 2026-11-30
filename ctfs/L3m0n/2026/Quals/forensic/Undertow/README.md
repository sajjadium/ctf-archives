50 TRP

by mr.V_007
Hard
Started at 500 TRP. Falls as more studios solve it, down to 50.

The task
Scenario: nas-srv01 is a small staging NAS deployed in the engineering instrumentation lab. The device was abruptly decommissioned and pulled off the rack after an on-call engineer reported that a crucial key-rotation script (rotate_keys.sh) had gone missing from the operations directory, and an unfamiliar .bak backup file was sitting beside it.

The lab's sealed credential vault (vault.bin) is still intact on the filesystem, but without the key derivation logic from the original script, operations cannot recover the backup service credentials or the master recovery token (the flag).

A bit-stream forensic disk image of the NAS storage partition has been captured for analysis: nas-srv01.img.xz.

Your objective: Investigate the filesystem image, recover the legitimate key rotation logic, and unseal the vault to retrieve the recovery token.

File Link: https://drive.google.com/file/d/1Ym9t2FTJ9LhbBJgapumK9p90BfH6yolA/view?usp=sharing
