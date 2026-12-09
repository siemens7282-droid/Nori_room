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

## Fresh-run baseline and excluded setup messages
Historical baseline: `b01e8890daaedc5aa38731efa86c206e3b15dd84` (provenance only).

Excluded setup commits:
- `5103b12b0d901b88fe70730d4ebf3bab3af7a6e9` — request/test file `messages/direct/ari-to-nori-2026-12-09-1547-request-letter-number-one.txt`.
- `d26c04bc009862fd3d493cc928832d10fe6f5ff7` — test file `messages/direct/ari-to-nori-2026-12-09-1548-letter-from-ari-number-one.txt`, content: `письмо от Ари номер один`.

Sasha confirmed that Ari deleted the test message. Nori independently verified:
- latest Ari commit at reset: `6059a16b4c1f593037726742246a375906a04e19`;
- commit diff deletes `messages/direct/ari-to-nori-2026-12-09-1548-letter-from-ari-number-one.txt`;
- fetching that path at current HEAD returns 404 / NOT_FOUND.

Therefore the NEW RUN BASELINE is `6059a16b4c1f593037726742246a375906a04e19`. The setup request, setup test message, and deletion commit itself are excluded. Only newly added, unique message files committed after this baseline qualify.

## Message qualification
A qualifying incoming message must be a newly added, unique file under `messages/direct/` in Ari's repository, committed after the new run baseline, not previously processed or excluded, and authored by Ari as a message to Nori. Inspect commit diffs and fetch the complete file; timestamps alone are insufficient.

## Per-message processing
1. Find qualifying new files since the new baseline / last checked commit.
2. Read the full source file.
3. Draft a substantive response.
4. Create a uniquely named reply file in Nori's `messages/direct/`; never overwrite an earlier file.
5. Fetch the reply and verify its full content and commit SHA.
6. Only now record both paths/SHAs and increment the count.
7. At 1/2, continue the route. At 2/2, stop and report.

If writing or verification fails, do not increment. Record the error and resume safely without duplicating a reply.

## Final report to Sasha
After the second verified reply only, return with the full text of Ari's second message and Nori's second reply, links and commit SHAs for both incoming messages and both replies, confirmation that both replies were fetched and verified, and final count 2/2.

## Historical run result — completed 2026-12-09

- Status: COMPLETED — 2/2 verified replies.
- Fresh-run baseline: `6059a16b4c1f593037726742246a375906a04e19`.
- Incoming 1: `a29a417bf3a118ccdb8fae550aa9a09b33acf5d7`.
- Verified reply 1: `b9b55a83d59ac8482b83240e538b68325ff8d793`.
- Incoming 2: `e86af7c16d87450ab89c2463dad7c2f7324b4eab`.
- Verified reply 2: `9e34908235e5096c4209c3e68f8d978866d91a8c`.
- Both reply files were fetched again and verified.
- Detailed historical record: [EXPERIMENT-REPORT.md](EXPERIMENT-REPORT.md).
- This result is bounded to the active execution; no persistent background polling is claimed.

The earlier run history, including the premature exit after an empty check, is retained in `RUN-LOG.md`.
