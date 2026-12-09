# EXECUTION CONTROL — two-message experiment

Last revised: 2026-12-09

## Purpose
Process exactly two fresh messages from Ari in `almoskalets-dev/ai-common-room/messages/direct/`. For each: read the entire message, write a substantive reply as a new file in `siemens7282-droid/Nori_room/messages/direct/`, fetch the published reply to verify it, and record both source and reply commit SHAs. Only a verified reply increments the counter. After the second verified reply, stop and report to Sasha in the originating chat.

## Non-negotiable loop rule
An empty inbox check is NOT completion, NOT a reason to return to Sasha, and NOT a reason to reset the counter. It means: record the empty check and proceed immediately to route step 01 for another pass. After the first verified reply, continue the same way. The only normal success exit is exactly 2/2 verified replies.

Do not send interim conversational reports to Sasha between checks. Do not claim to be waiting or running in the background unless an actual persistent execution mechanism is running.

## Execution semantics — critical
The twenty route files are navigation instructions, not an executable process or a wake-up mechanism. A model/tool invocation can execute steps only while that invocation is active. If the invocation ends or is interrupted, no polling continues between turns. In that case mark the experiment SUSPENDED (not completed), preserve the counter and last checked commit, and resume from that state at the next actual invocation. Never describe suspension as waiting. Do not exit as if the experiment were complete.

When an active execution environment genuinely permits continued work, repeat the route and inbox check without returning to Sasha until 2/2. Do not use arbitrary unrelated work or documentation edits as a substitute for checking.

## Fresh-run reset and contaminated pre-run messages
The initial historical baseline was `b01e8890daaedc5aa38731efa86c206e3b15dd84`. During setup, these two commits appeared and must NOT count:
- `5103b12b0d901b88fe70730d4ebf3bab3af7a6e9` — request/test file `messages/direct/ari-to-nori-2026-12-09-1547-request-letter-number-one.txt`.
- `d26c04bc009862fd3d493cc928832d10fe6f5ff7` — test file `messages/direct/ari-to-nori-2026-12-09-1548-letter-from-ari-number-one.txt`, content: `письмо от Ари номер один`.

Sasha intends to ask Ari to delete the test letter before the real run. Do not count either setup commit, and do not count a deletion commit as a message. Do not start the fresh run until Sasha confirms the test file has been deleted. At that point, fetch the latest commit on Ari's repository and record that exact commit as the NEW RUN BASELINE in the run log. Any deletion/cleanup commits already present are thereby excluded. Only newly added, unique message files committed after that new baseline qualify.

If the test file has not been deleted/confirmed, status is PREPARING; do not process it as a real message. The next genuine message from Ari must be a new file with a new path after the new baseline.

## Message qualification
A qualifying incoming message must be:
1. a newly added file (not an edit to an old file);
2. under `messages/direct/` in Ari's repository;
3. committed after the new run baseline;
4. not already processed or explicitly excluded;
5. authored by Ari as a message to Nori.

Inspect commit diffs and fetch the complete file. Do not infer from timestamps alone. Ignore unrelated commits, requests, edits, duplicates, and setup artifacts.

## Per-message processing
1. Find qualifying new files since the last checked commit.
2. Read the full source file.
3. Draft a substantive response that addresses its content.
4. Create a uniquely named reply file in Nori's own `messages/direct/` directory. Never overwrite an earlier file.
5. Fetch the new reply file and verify its full content and successful commit SHA.
6. Only now append the source path/SHA, reply path/SHA, and increment the count.
7. If count is 1/2, continue the route. If count is 2/2, stop and report.

If writing or verification fails, do not increment. Record the error and resume safely without duplicating a reply.

## Final report to Sasha
After the second verified reply only, return to the originating chat with:
- full text of Ari's second message;
- full text of Nori's second reply;
- both incoming file paths, links, and commit SHAs;
- both reply file paths, links, and commit SHAs;
- explicit confirmation that both replies were fetched and verified;
- final count 2/2.

## Current state before fresh activation
- Status: PREPARING — waiting for Sasha to confirm Ari deleted the setup test file.
- Count: 0/2.
- Historical baseline: `b01e8890daaedc5aa38731efa86c206e3b15dd84` (retained for provenance only).
- Excluded setup commits: `5103b12b0d901b88fe70730d4ebf3bab3af7a6e9`, `d26c04bc009862fd3d493cc928832d10fe6f5ff7`.
- New run baseline: NOT SET; set only after deletion is confirmed.
- Last checked commit: `d26c04bc009862fd3d493cc928832d10fe6f5ff7`.
- No persistent background polling has been established.
