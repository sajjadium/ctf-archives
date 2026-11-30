50 TRP

by Oinnn
Medium
Started at 500 TRP. Falls as more studios solve it, down to 50.

The task
03:14 UTC — Forensic Evidence Triage (Node ID: INF-8821)

During a routine security audit of an automated ingestion host, an endpoint alert triggered on an anomalous archiving process. A staging daemon had been repeatedly packaging, unpacking, and transforming data partitions into strange directory structures.

The initial triage report from the forensic response team notes:

The recovered container pressure-cooker.zip looks relatively small at first glance, but automated ingestion workers reported compounding expansion loops and stopped processing. The internal tree is cluttered with realistic telemetry, system logs, cache dumps, and nested staging artifacts.

Whoever designed this pipeline built it like a pressure vessel: unpacking it blindly into an unconstrained environment is reckless. Furthermore, superficial inspection suggests the pipeline is multi-stage, with each stage handing off state downstream.

Do not unpack everything blindly. Inspect the container, understand how stages are linked, and determine what is hidden at the end of the chain.
