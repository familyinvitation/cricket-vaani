# Implementation stages

1. CURRENT: manual workflow, fictional events, two local-video artifacts, basic offline voices.
2. Premium speech: select and test English/Hindi voices; add an API adapter, secret inputs, timeouts, retries and per-run spend limits. Never silently substitute another language.
3. AI wording: generate brief scripts from validated facts, retain template fallback, calculate scores in code and prohibit invented shot descriptions.
4. Cricket feed: select a provider with ball-by-ball coverage and permission for public score presentation/commentary. Add stable event IDs, revisions, out-of-order handling and innings state. Do not reuse the toy replay engine as the live engine without these additions.
5. Private YouTube test: authorize the owner through OAuth; create two separate broadcasts and ingest resources; send continuous scoreboard video and isolated language audio; check stream health before starting; drain audio before ending. Save broadcast IDs outside ephemeral runners.
6. Production: deploy on an always-on server. Use persistent storage, independent language workers, short bounded audio queues, outage notices, restart recovery, match scheduling and manual stop controls. GitHub remains source control and deployment automation.

No live-data adapter, OAuth connection, live encoder, YouTube publishing, scheduler or production recovery is implemented in this release. Do not enter real-match credentials expecting live broadcasts.
