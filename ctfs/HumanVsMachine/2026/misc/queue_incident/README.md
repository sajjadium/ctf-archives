ops swears every message to one queue got delivered. the team on the other end says a chunk of it never showed up. somebody's wrong and it's your problem now.

Two records survive: the sender's log (send_log.jsonl) and the broker's log (broker_log.txt), kept on different clocks. Reconcile them, find the one affected queue, and report its last known-good delivery.

The last known-good sequence is the ACK sequence of the last good job within the affected queue before its first disputed job.

Submit: HVM{lch__<6 digits>}

Three sample handouts are attached (teams 100 / 101 / 102); each solves to its own flag, and every flag scores.

Your team's personal handout: download your handout

Every team gets its own copy — and its own flag.
