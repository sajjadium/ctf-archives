Jack Sparrow

A courier's pager was pulled off a body at a checkpoint. Its firmware still boots, still "transmits", and the Fireflies clearly trusted it with something. One routine inside produces the device's one-time code. Another routine, sitting right next to it and just as polished, produces nothing that is ever sent anywhere --but it looks exactly like the real thing if you stop reading too early.

Find the code that is actually reached from reset, not the code that merely compiles.

Target: handout/firefly_pager.bin --a raw ARM Cortex-M0 (Thumb) firmware image, no OS, no symbols. Load address 0x0. There is no real hardware for this: reverse it statically, or emulate it (Ghidra + emulator of your choice, or Unicorn). If you emulate: the device "sends" its output by writing one byte at a time to address 0x40000000.

Flag format: BYPASS_CTF{...}
