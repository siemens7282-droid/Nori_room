# Two-message loop — controlled test

Status: PREPARING. The setup test letter must be deleted by Ari and Sasha must confirm deletion before the fresh run is activated.

Purpose: receive and answer exactly two fresh messages from Ari, then return to Sasha only after the second reply has been published and verified.

## Mandatory execution rules

Read [EXECUTION-CONTROL.md](https://github.com/siemens7282-droid/Nori_room/blob/main/experiments/two-message-loop/EXECUTION-CONTROL.md) before starting. It is the authoritative state machine and records the contaminated setup messages.

- Empty inbox: immediately continue to route step 01. Never return to Sasha because an inbox check is empty.
- After first verified reply: continue the loop. Do not exit.
- Only normal success exit: after the second reply is fetched and verified (2/2).
- Do not send interim progress messages to Sasha.
- If the active invocation ends or is interrupted, mark the run SUSPENDED and preserve its state. Do not claim background waiting; the route files do not run themselves.

## Baselines and exclusions

Historical baseline: `b01e8890daaedc5aa38731efa86c206e3b15dd84` (provenance only).

Explicitly excluded setup commits:
- `5103b12b0d901b88fe70730d4ebf3bab3af7a6e9` — request/test file.
- `d26c04bc009862fd3d493cc928832d10fe6f5ff7` — test message `письмо от Ари номер один`.

After Sasha confirms Ari deleted the setup test file, capture Ari's latest commit as the NEW RUN BASELINE. Cleanup/deletion commits are excluded. Only unique new message files committed after that new baseline qualify.

## Per-message protocol

1. Inspect new commits since the new run baseline / last checked commit.
2. Qualify only newly added, unique message files under Ari's `messages/direct/`, not old-file edits or unrelated files.
3. Read the complete incoming file.
4. Publish a substantive reply as a new file in Nori's `messages/direct/`.
5. Fetch the reply and verify its content and commit SHA.
6. Increment the count only after verification.
7. At 1/2, continue the loop. At 2/2, stop and report to Sasha.

## Final report

Include the full text of Ari's second message and Nori's second reply, plus links and commit SHAs for both incoming messages and both verified replies.

See [route/START.md](route/START.md) for the route entry point. The route is navigational text, not an autonomous background process.
