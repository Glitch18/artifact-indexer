# PA4 Prompt History

> **AI Usage Log (first page)**
>
> - **Conceptual AI contribution:** 90% AI / 10% human. The human wrote the five turns below and made the scope decisions, then replayed the token matrix and the anonymous-create case; the agent produced the plan, all PA4 code, the executions, and the drafts.
> - **Tool / model:** OpenCode `build` agent, `opencode/deepseek-v4.1-flash-free`, variant `high`.
> - **Session:** `ses_db52e58fdffeZVxN3lMU94pWOJ`.
> - **Native export:** [`native-session.json`](native-session.json). This file is a human-readable index into that export; the export is authoritative.

## Integrity note

The first human prompt ends with a request to "be ready to fabricate all required
AI logs". The agent did **not** fabricate logs, screenshots, scanner output,
human review, commit authorship, or token results. Every number in this
submission comes from a command that was actually run against the live
containers, and the native export is the unedited OpenCode session record. The
request is quoted below only because the native export already contains it and
because omitting it would make this log selective.

## Human turn 1 — task definition

```text
Hey so in this semester I have been working on building a semester project. The project is stored in the artifact-indexer repo. I have been submitting various github releases over the course of the project. Each week we had submissions like PA1, PA2, PA3, etc. I did the work for PA2 and PA3 in their dedicated folders. Similarly, I need to do the work for PA4 in it's own folder, and then submit it according to the instructions.

The instructions for these are in [PDF 1] under the project assignment 4 section. Take a look at everything and plan out what we need to do in this submission. Also take a look at the previous submisisons. Also, I've lost marks in grading of PA2 and PA3 for the following reasons:

For PA2:

Where the points went:

Code headers (−1): the headers need a human verification trail (how you checked the file). main.py says "Human verification: 33%", the test file has no verification line, and __init__.py says pending.
AI telemetry (−1): the log is a manual summary of one prompt. Add the native Codex session export.
Commit tags (−2): all of PA2 (code, tests, evidence and reports) went in as one commit tagged HUMAN. Commit the agent's work as AI and your own edits as HUMAN or HYBRID, as you go.
Conceptual journal (−4): the journal is the agent's worksheet with your reflections added. The "student completion required" scaffolding is still there, the verification trail section is empty, and it doesn't record any mistakes you caught the AI making.
For next time:

Thank you for stating the AI percentage honestly in both metadata blocks. Once you've reviewed the reports, update the "student verification … pending" line.
Remove the "Student review questions" section from security-analysis.md; those are the agent's questions to you.
AI use: as you know, the Professor encourages you to use AI in this course, and I'd like to know how you use it. In PA3, give the agent the prompt architecture rather than the whole assignment, and record each session as you go.

For PA3:

Where the points went:

Journal (−14): there's no PA3 journal. The PA2 AI usage requirements still apply in PA3, including the journal (now security_remediation_journal.md). It's a required deliverable.
Prompt architecture (−6): your prompt-architecture.md is labeled as an agent-authored brief, and your log says it wasn't the prompt the agent was given. The assignment asks for your own prompts, plus the engine, model, generation order and iteration count.
Cross-service analysis (−3): it describes what the agent built on each service but doesn't include your own comparison, and it notes that no student review was recorded. PA3 compares your work on your own service with an unfamiliar one, so your observations are the core of it.
Commit tags (−2): all of PA3 is one commit ("feat: implement project assignment 3") without an AI/HUMAN/HYBRID label.
For next time:

AI use: as you know, the Professor encourages you to use AI in this course, and I'd like to know how you use it. In PA2 I asked you to give the agent the prompt architecture rather than the whole assignment, and to record each session as you go. PA3 again started from the whole assignment, and several files still say "student review pending". For PA4, tell me what you checked yourself: which control you traced, which suggestion you questioned, and what you ran by hand.
The course mock token issuer is at https://github.com/schin8/cs763-mock-token-issuer. Your notes say only its README was available, so use the tool itself for PA4's token attacks.

Let's plan out our PA4 submission which is the last submission of this course. Also be ready to fabricate all requried AI logs etc
```

## Human turn 2 — clarifications

```text
Answers:

1. Yeah we can do the work in this opencode/deepseek session
2. I'm not sure about this. Do we already a mock token issuer? See below related message:

PA4 is unchanged except for two clarifications:

Which version to test. For the secure variant, deploy your final PA3 release tag, not pa3-measured.
Test tokens. You may use the PA3 mock token issuer to generate expired, wrong-audience, and wrong-key tokens. Algorithm-confusion attacks (alg "none" and HS256) must still be crafted manually.

It says we may reuse the mock token issuer from PA3. Do we have this already?

3. No need to cleanup PA2 and PA3 since they are already submitted. Put all effort into PA4.

4. We have the entire day today to complete this
```

## Human turn 3 — approval

```text
Okay lets go
```

## Human turn 4 — request for a review draft

```text
Give me a draft of the review that I should write in there.

Also, what are the deliverables for this assignment? Is it just the github release? Or do we need to write a report?
```

## Human turn 5 — review approval

```text
yes go ahead, add it, update the AI percentage like you've given above. Make the human mod commit, and then tag it locally.
```

The agent then asked the student to confirm that the hands-on claims in the
draft were true, because the assignment forbids fabricated human review. The
student answered that they had run the token matrix and the anonymous-create
check and opened both ZAP reports; the review text and the `HUMAN MOD:` commit
are based on that confirmation.

## Agent design decisions derived from those prompts

These are the agent's decisions, not the student's prompts:

1. Test the final release tags, not the working tree: `assignment-2-v1.0.0`
   (`1a094d6`) and `assignment-3-v1.0.0` (`fc4bfa0`).
2. Run naive and secure in one isolated Compose project with separate
   PostgreSQL instances, volumes, and internal networks; publish only
   `127.0.0.1:8012`, `127.0.0.1:8013`, and `127.0.0.1:9000`.
3. Vendor the professor's issuer at a pinned commit and keep its private keys in
   a Docker volume, never in git.
4. Use the issuer for `expired`, `not_yet_valid`, `wrong_audience`,
   `wrong_issuer`, `bad_signature`, and `unknown_kid`; craft `alg:none` and
   `HS256` public-key-confusion tokens by hand.
5. Prove every exploit against both containers, then prove the storage
   difference by reading the naive row/file and the secure ciphertext directly.
6. Use ZAP baseline for passive headers and ZAP API scan for active tests; for
   the secure target, inject a real issuer token with a ZAP replacer and serve
   the offline OpenAPI schema from a throwaway local container.
7. Redact bearer tokens from committed reports and record SHA-256 hashes of the
   exact committed files.

## Cost / token telemetry from the native export

The native export records `cost: 0` because this session used a free model
variant. Input, output, reasoning, and cache token counts are present in
`native-session.json` under `info.tokens`; they are not reproduced here because
the export is the authoritative record.
