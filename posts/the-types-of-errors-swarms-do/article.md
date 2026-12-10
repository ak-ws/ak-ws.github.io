# The Types of Errors Swarms Do

We’re building an agent swarm to investigate possible financial wrongdoing in Enron’s public corpus of 517,389 emails. Agents search the evidence, test competing explanations, and build accounts of who did what. The aim is source-backed narratives and proposed charges, with historical charges reserved for a separate evaluation. This post covers failures encountered while building and testing the system, alongside a lesson from a separate Qwen/PPO training investigation.

A swarm can produce useful individual responses and still fail as a system. Our Enron experiments exposed reasoning, tool, handoff, scheduling and recovery failures. Calling every failure an agent mistake hides the part that needs repair.

These are some things to take into consideration if you are building your own harness or designing agent swarms from the ground up. The examples are practical design considerations drawn from our own experiments.

## Errors observed so far

| Error | What happened | Prevention |
|---|---|---|
| The agreed goal disappears across iterations | The need for a clear investigative end goal was discussed repeatedly but was not consistently carried into later planning and working instructions. | Preserve a versioned mandate through assignments, handoffs and completion checks; intermediate activity must remain connected to the intended result. |
| Technically valid probes drift from the research decision | A selected Qwen/PPO mismatch was traced deeper into model internals while representative frequency and learning comparisons remained unanswered. | Require each new probe to state which experimental decision its result would change; bound diagnosis before extending it. |
| Unfinished work without an owner | Four source-part tasks across three emails were left in terminal review, with two duplicate copies waiting. The queue stopped without assigning a reviewer. | Every unfinished item needs an owner, next action and escalation deadline; empty runnable queues are not completion. |
| Stale recovery overwrites success | Cached old failures reopened 31 completed tasks. | Completed-version guards and recovery regression tests; restore from successful receipts without rebilling. |
| Formatting becomes a research blocker | Useful replies triggered repeated repair calls over acknowledgements and identifiers. | Tolerate harmless variations while validating actual evidence handles. |
| Evidence lost during handoff | Reviewers lacked To/Cc headers extractors had used. | Pass relevant source context and distinguish recipient roles from approval. |
| Wrong material reaches the model | Nested bounced emails included encoded attachments; requests touching three copies totalled 1,012 calls in the first pilot. This is an overlapping subset, not additional spending. | MIME/typed-record preprocessing and context-aware duplicate reuse. |
| Ambiguity becomes false precision | 'Next Thursday' was assigned a calendar date despite ambiguity. | Preserve qualifications instead of guessing. |
| Tool boundaries damage inputs | CRLF normalization failed checksums on intact files; malformed header bytes stopped extraction. | Test real encodings/newlines and complete execution paths. |
| Scheduling wastes elapsed time | Ten Python preparation workers finished all batches before six API callers started. | Start callers after a small backlog, then overlap production and consumption. Credentials were separately unavailable during that preparation run. |
| Authentication failure halts work silently | An invalid OpenRouter key stopped paid dispatch until a manual check. | Central failure capture, visible alerts, explicit credential blockers and safe resume. |

## The objective must survive the conversation

Another failure is forgetting a requirement that was settled many iterations earlier. In our Enron work, that requirement was fundamental: the swarm investigation should have a clear end goal. Remembering the next stage is insufficient if the system loses why those stages exist.

A swarm can keep searching emails, extracting patterns, writing hypotheses, and producing narratives while drifting away from the intended investigation. A stage list and a queue of executable tasks do not, by themselves, preserve the success criterion. The requirement may still exist in an old document or chat message but be absent from the working instructions used for the next decision.

The current agreed endpoint is to investigate the Enron collapse and financial irregularities, determine what happened and who did what, and produce evidence-assessed proposed charges with counterevidence, missing elements, and uncertainty explicit. Comparing the result against historical charges belongs to a separate evaluation. This describes the current mandate, not a claim that every earlier version used the same endpoint.

The proposed safeguard is a durable, versioned mandate, with a short relevant statement included in each assignment and handoff. The coordinator should check how a task advances the mandate; reviewers should assess completion against it. User-approved changes should update that record explicitly rather than being reconstructed from memory. Discovery can still explore incomplete leads, and evidence may establish an ordinary explanation or fail to support a charge. A clear goal must not become pressure to invent wrongdoing.

A prevention test should simulate a long sequence of revisions and a fresh-agent handoff: can the agent recover the latest approved objective and explain how its next action serves it? This safeguard is proposed for the next swarm implementation; it is not claimed as an already tested capability.

Each expanded entry should record the failure layer, reproduction, measured impact, fix, regression test and recurrence. Processing counts are not proof of factual or legal accuracy. These cases will become failure-injection tests for the new supervised investigation pilot.


## Scheduling boundaries are not failures

The first live pilot exposed two controller/tool mistakes: the coordinator tried to assign a source-discovery job to an investigation-only worker, and a six-call scheduling boundary raised an exception despite saved partial progress. Role guards correctly prevented an invalid assignment, but the coordinator lacked explicit capabilities and treated rejection as a system failure. We now expose allowed stages and return eligible workers as a normal declined assignment without changing the job. Six-call work slices now yield a pending continuation with saved conversation/round and clear the technical retry count; they do not create a failure. The pilot deadline and spending cap remain unchanged. We paused and drained the run, preserved source records, findings and request receipts, and tested resumption across two six-call slices plus role rejection without an incident. All 63 tests pass. Lesson: cooperative scheduling boundaries and correctable model tool choices must not masquerade as failed research or consume technical recovery retries.


## Python workers are not native threads

The native error was traced to an ineffective thread limit. A fresh Runpod process reported 128 CPUs and FAISS/OpenMP's default of 128 threads. Setting the limit to two in the main thread left four Python worker probes at 128 each: the setting did not constrain other calling threads. The original code applied this limit only while loading the shared index, so later workers could start oversized native pools. This provides a concrete oversubscription mechanism consistent with the repeated BLAS allocation errors and SIGSEGVs; no claim is made that we reproduced every detail of the original native crash.

The investigation package now sets OpenBLAS/OpenMP/MKL and related numerical environment limits to one before numerical imports. Every vector-search call explicitly sets FAISS's limit in its own calling thread. Loading and querying the shared index is serialized by a lock. Model/API workers remain concurrent. Child processes enable Python fault tracing to improve native-crash diagnostics. Source email data, embeddings, findings, summaries and request receipts are unchanged.

All 68 tests passed on Runpod, including fresh-process worker defaults with deliberately oversized inherited environment settings and 32 deterministic searches across eight workers that attempt to reset OpenMP to 128. An additional offline test used the real 886,044-vector, 1,536-dimensional index: 24 searches across eight concurrent callers; all results identical, every worker at one native thread, 14.84 seconds after index load, 5,280.95 MiB peak RSS, zero paid calls. Index load and initial search took 24.69 seconds. The measurements come from retained regression and offline-acceptance receipts. Aggregate results are included in the companion summary.

Lesson: constrain native numerical concurrency in every calling thread and before library initialization. A Python worker count is not a native thread count. Test actual parallel retrieval against the real index before launching the model swarm; pure mocked model/tool tests cannot detect a BLAS/OpenMP process crash.


## Correct probes can still answer the wrong question

A separate Qwen/PPO experiment exposed another kind of goal drift. The rollout engine records a probability when it samples a token. Before any weights change, the PPO trainer can assign that same token a different probability. We wanted to measure how often this mismatch occurs on representative training examples, whether accounting for it changes learning, and the throughput of a reliable training setup.

Checking token IDs and reconstructing scores from raw model outputs was necessary to establish that the mismatch was real. After that, we kept tracing one selected prefix deeper into the model: substituting intermediate values from a single-example run into batched runs, locating differences in later blocks, and repeating a block-level comparison with another backend. Those probes produced real evidence about that example. They left the representative frequency estimate and matched PPO learning result unanswered.

The plan kept unexplained outliers open, and later stages depended on approval of that diagnosis stage. An executor could propose a sound next probe and a reviewer could verify it, without either having to explain how its result would change the PPO experiment. The research question had shifted from “Can we trust these scores?” to “Which internal operation caused this difference?” without an explicit decision to change scope.

One identifiable stretch ran from 7:59:54 p.m. to 9:54:09 p.m. Pacific on December 9, 2026: about 1 hour 54 minutes elapsed, including 36 minutes of H100 lease time across six jobs. The remainder includes time between leases. The timestamps are measured; calling those jobs a detour is our retrospective judgment that the representative comparison could have proceeded without their answers. This is neither a total for goal drift across the investigation nor a measure of GPU time for the whole elapsed interval. Earlier measurement checks were necessary, and some later probes addressed explicit user requests.

The revised focused plan ends generation and replay once each engine has a comparable mismatch summary on representative prompts, with token alignment and sampling semantics checked. A valid large discrepancy becomes input to the learning experiment. Before scheduling another kernel probe, ask: “Which PPO comparison would change depending on this result?” If the comparison would proceed either way, save the mechanism question for follow-up.

For a swarm harness, preserving the goal is only part of the solution. Require each proposed extension to explain the decision it will inform. Reviewers should assess whether that decision still serves the experiment, alongside checking the technical quality of the work. Otherwise, a series of individually correct approvals can sustain an unbounded diagnosis.

## Applying these lessons to your own harness

When designing a swarm from the ground up, decide how it will preserve the goal, own unfinished work, pass evidence between agents, distinguish a normal pause from a failure, and recover without undoing success. Require follow-up probes to explain which research decision they will change. Test these paths with real source formats and realistic parallel retrieval before scaling the model calls.

The prevention column describes a mix of implemented fixes and design requirements. The reported tests demonstrate specific software behavior; they do not establish that the investigation is factually or legally correct. A scheduling fix, for example, does not validate the hypothesis being investigated.

## Evidence and scope

These examples come from retained experiment journals, source inspections, request receipts and regression results. The Qwen/PPO diagnosis example comes from that experiment’s “Mistakes swarms make” notes, which identify the six jobs and retained lease timestamps. The original research artifacts remain private. A [companion summary](data/experiment-summary.json) contains the aggregate measurements used here.

The foundation-processing checkpoint resolved 109,886 selected email outcomes and retained 102,833 active observations. Its ledger recorded $21.83332310 confirmed and $1.51670004 unresolved reservations. Those are foundation-stage figures, not the cumulative cost of subsequent investigation pilots. Reservations are not confirmed spending. Historical charges remain separate evaluation material rather than input to the investigating agents.
