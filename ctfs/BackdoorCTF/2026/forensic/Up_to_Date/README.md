Forensics
Author: abaddon

AcmeCorp has been compromised. Reconstruct the full timeline and recover the flag.

Flag format: flag{HASH} where HASH is the lowercase SHA-256 hex digest of the following five values concatenated in this exact order, with NO separators between them:

The CVE ID of the exploited vulnerability.
The timestamp, exactly YYYY-MM-DDTHH:MM:SSZ, when the artifact was removed.
A short secret string.
A second timestamp, same format as above, representing the real creation time on disk of the secondary payload.
An uppercase string representing an encoded piece of configuration left behind.
Source https://huggingface.co/datasets/abaddon28/uptodate/resolve/main/uptodate.zip?download=true
