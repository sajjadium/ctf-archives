50 TRP

by s4nj41
Medium
Started at 500 TRP. Falls as more studios solve it, down to 50.

The task
A developer at NovaCrypt Industries was tasked with encrypting internal system logs before storing them. He chose AES-256 — one of the strongest ciphers in existence. Confident in his choice, he wrote a quick Python script, encrypted the logs, and shipped it.

What he didn't realize was that he'd made a small but fatal mistake.

Last night, our field team pulled two files from a compromised backup server: the encryption script and the archive it produced. Buried in that archive, among routine system messages, is one encrypted entry containing a classified flag.

The cipher is unbreakable. The implementation is not.

Find the flaw. Recover the flag.

Flag format: L3m0n{...}
