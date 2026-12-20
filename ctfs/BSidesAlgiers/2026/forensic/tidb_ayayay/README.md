forensics database network
Thornwick Sites hosts WordPress/WooCommerce stores. Every store's database lives on SiteDB, one shared TiDB cluster, and each site's account is granted only its own schema.
Tonight the hourly grant-drift check found a database principal that nobody provisioned, and it holds global privileges.
The SOC preserved a 45-minute packet capture of the SQL node, its server log, the hosting edge logs and the platform's own records. Find out who did it, how, and what they changed.

Start with CASE-HANDOFF.md: it describes the evidence and the four findings to report.
Flag format: shellmates{<customer_id>_<connection_id>_<site_id>_<issue_number>}
Example (format only): shellmates{C-123456_2097152_st-0a1b2c_12345}

The archive is ~80 MB (~300 MB unzipped). Wireshark/tshark and standard command-line tools are enough.

Author: tarek-ait
