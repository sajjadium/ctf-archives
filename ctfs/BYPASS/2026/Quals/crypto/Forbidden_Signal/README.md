Jack Sparrow

The checkpoint's radio authenticator signs every patrol log with AES-GCM so nobody can fake an "all clear". Whoever built it was in a hurry: every transmission from this post uses the exact same nonce.

You intercepted two signed patrol logs sent under that nonce. You do not have the key, and you are not going to get it. You do not need it.

Forge a valid authentication tag for the transmission in target_aad / target_ct (given in the handout), the one the checkpoint has not seen yet but will accept the moment a correct tag arrives.

Flag format: BYPASS_CTF{<the forged tag, lowercase hex, no spaces>}
