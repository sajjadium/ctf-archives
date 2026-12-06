a sealed load left last night and nobody agrees who sent it. you've got the terminal backup and the driver's sealed trip envelope. match them up, rebuild the one-time desk credential, then go talk to the desk. it's still open.

THE DESK IS LIVE: https://tools.openpandora.tech/desk

POST /desk/auth with JSON {"credential": "..."} opens your session; after that, send the credential in the X-Desk-Credential header.
GET /desk/ledger lists the desk entries. POST /desk/unlock with {"entry": n, "ref": "..."} presents a value for a sealed entry.
Desk rules, as posted: five wrong credential passes lock your line for fifteen minutes; fifteen wrong presentations in a session seal that session's unlocks. Desk state is kept per credential -reconnecting resumes your session, it never resets it.
Finding form: HVM{desk_<FAULT_CODE>_--}. The bundle carries the three team handouts (100 / 101 / 102); play your own team's records -every staged flag scores.
