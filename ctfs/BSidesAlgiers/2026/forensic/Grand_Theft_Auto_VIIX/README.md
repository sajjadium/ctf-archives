Our V2X misbehaviour detection system flagged unusual lamp behaviour from one of the vehicles on the network. We suspect that vehicle is compromised and is leaking data off the fleet.

We dumped the memory of its V2X client process, together with the process log, for investigation.

Find what is being leaked.

The dump is from a 64-bit Linux x86-64 process. The executable is not included and neither are its symbols. The vehicle was not alone on the network and other stations were transmitting.

Author: Rxxxf
