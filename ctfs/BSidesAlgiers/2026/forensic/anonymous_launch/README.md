network disk tls forensics
The egress monitor flagged TLS from the data-platform segment to a destination with no allowlist entry. The alert detail expired before triage; all that is left is the minute.
Jobs reach the orchestrator through a control-plane proxy, workers run them against the warehouse, and one worker's debug TLS key log was purged when it was recycled.
You have the segment capture, the proxy, orchestrator and warehouse logs, the egress allowlist, a key inventory, and an image of that worker's state volume. Find what directed the worker, the identity it presented, and what came back.

Start with CASE-HANDOFF.md.
Flag format: shellmates{s3://<bucket>/<prefix>_<username>:<secret>_<64 lowercase hex characters>}

Wireshark or tshark, jq, The Sleuth Kit, gzip and coreutils are enough.

Author: tarek-ait
