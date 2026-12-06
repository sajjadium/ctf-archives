# Quick start

Your car runs on the game server. `car-game-connect` is its cockpit, and with `--bus udp` it also bridges the car's CAN bus to a virtual bus on your machine, where `vcar` can talk to it.

Both programs are static Linux x86_64 binaries. On Windows use WSL2; on macOS use a Linux VM.

```bash
chmod +x car-game-connect vcar
./car-game-connect HOST --bus udp
```

The keys are on screen: `w` `a` `s` `d` to drive, `p` for the autopilot, Enter to say you're ready in the lobby, `q` to quit.

While the client runs, use `vcar` in a second terminal on the same machine:

```bash
./vcar dump                     # every frame on your car's bus, like candump
./vcar send 7E0#0322F190        # put one frame on the bus, like cansend
./vcar uds engine info          # a UDS request to the engine, decoded
./vcar uds engine               # a UDS prompt; type help for shortcuts
./vcar uds 7e3 22 F197          # any ECU by its request ID (it answers on that ID plus 8)
```

The virtual bus is UDP multicast on loopback (239.255.67.65:47000), so the client and `vcar` must run on the same machine. Anything you put on your car's bus marks it tuned: its laps stay off the leaderboard.
