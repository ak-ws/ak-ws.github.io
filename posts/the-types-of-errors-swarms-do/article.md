# The Types of Errors Swarms Do


A swarm can produce useful individual responses and still fail as a system. Our Enron experiments exposed errors in reasoning, tools, evidence handoff, scheduling, and recovery. Calling everything an “agent failure” hides what actually needs fixing. Some mistakes came from models; others came from the code and operational decisions surrounding them.

This blog records mistakes we actually observed, their consequences, and the changes they motivated. It is separate from the main investigation blog. Proposed prevention measures are distinguished from fixes already tested.

## Errors observed so far

| Error type | What happened | Consequence and lesson |
|---|---|---|
| **The agreed goal disappears across iterations** | The Enron investigation needed a clear end goal, discussed repeatedly, but that requirement was not consistently carried forward into later planning. Agents could describe the next task without explaining what the investigation ultimately had to deliver. | Store a versioned mandate outside conversation history. Carry it into assignments, handoffs, reviews, and completion checks; preserve user-approved changes explicitly. Activity and intermediate artifacts are not substitutes for the intended result. |
| **Unfinished work without an owner** | Four unresolved source-part tasks across three emails were left in review. The controller stopped without assigning a reviewer; two duplicate copies depended on those outcomes. | Recording a problem is not the same as assigning work. Every unfinished item needs an owner, next action, and escalation deadline. Fifteen smaller single-task requests subsequently completed the remaining source work. |
| **Stale recovery overwrites success** | Restart recovery replayed older cached failures and reopened **31 completed tasks**. | Recovery must preserve newer successful states. We added a completed-task guard and a regression test, then restored those tasks from their successful saved responses without new API calls. |
| **Formatting becomes a research blocker** | Usable responses triggered retries because acknowledgements or identifiers were formatted differently. Missing legacy-link annotations could reopen otherwise useful extraction work. | Accept harmless formatting variations and preserve partial results. Keep unresolved annotation links separate from source extraction. Evidence references still need validation; tolerance must not turn unknown citations into support. |
| **Evidence lost during handoff** | Reviewers lacked To/Cc headers that extractors had used. One reviewer consequently requested context that was already available in the original email. | Give reviewers the relevant source context used for extraction. Distinguish being copied on an email from approving or participating in the underlying transaction. |
| **The wrong material reaches the model** | Encoded attachments inside bounced emails were treated as readable evidence. Three copies of a returned-mail message were each split into 154 tasks. Requests touching those copies totalled **1,012 calls**, with **$0.94729540 confirmed**. | Parse source formats before dispatch. Separate readable MIME text, binary attachments, calendar records, and contact lists. The call/cost figures overlap other pilot totals and must not be counted as additional spending. |
| **Ambiguity becomes false precision** | An extractor converted “next Thurs.” into a specific date, although the source allowed more than one interpretation. A reviewer also confused an email send date with an article publication date. | Preserve relative phrases and uncertainty. Keep send dates, quoted-message dates, publication dates, and described event dates separate. |
| **Tool boundaries corrupt valid inputs** | Python’s universal-newline reading converted CRLF to LF, causing intact request files to fail checksum checks. Separately, a surrogate-escaped byte in a raw header caused a UTF-8 encoding exception and halted the controller. | Test realistic encodings and line endings. Preserve original bytes and hashes; use explicitly derived readable representations where necessary. A local tool error must not consume a model’s semantic retry allowance. |
| **Scheduling wastes elapsed time** | We used **10 Python preparation workers**, but waited for all batches before starting six API callers. The preparation workers were ordinary processes, not model agents. | With valid credentials, start consumers after a small validated backlog is ready and overlap preparation with submission. This improvement is recorded for the next run; its speedup has not been benchmarked. The credential was unavailable during preparation, so that was also a separate constraint on this run. |
| **Credential failures halt unattended work** | OpenRouter returned HTTP 401, stopping paid processing until we checked it manually and configured a replacement key. | Distinguish authentication failure from source or model failure. Preserve queued work, alert the operator, and resume only after validation. HTTP 401 established rejection of the key, not whether it had expired or been revoked. |

## The objective must survive the conversation

Another failure is forgetting a requirement that was settled many iterations earlier. In our Enron work, that requirement was fundamental: the swarm investigation should have a clear end goal. Remembering the next stage is insufficient if the system loses why those stages exist.

A swarm can keep searching emails, extracting patterns, writing hypotheses, and producing narratives while drifting away from the intended investigation. A stage list and a queue of executable tasks do not, by themselves, preserve the success criterion. The requirement may still exist in an old document or chat message but be absent from the working instructions used for the next decision.

The current agreed endpoint is to investigate the Enron collapse and financial irregularities, determine what happened and who did what, and produce evidence-assessed proposed charges with counterevidence, missing elements, and uncertainty explicit. Comparing the result against historical charges belongs to a separate evaluation. This describes the current mandate, not a claim that every earlier version used the same endpoint.

The proposed safeguard is a durable, versioned mandate, with a short relevant statement included in each assignment and handoff. The coordinator should check how a task advances the mandate; reviewers should assess completion against it. User-approved changes should update that record explicitly rather than being reconstructed from memory. Discovery can still explore incomplete leads, and evidence may establish an ordinary explanation or fail to support a charge. A clear goal must not become pressure to invent wrongdoing.

A prevention test should simulate a long sequence of revisions and a fresh-agent handoff: can the agent recover the latest approved objective and explain how its next action serves it? This safeguard is proposed for the next swarm implementation; it is not claimed as an already tested capability.

## The queue lesson

Agents and controllers can appear idle when remaining work has no defined route forward. In our case, the system did not need another broad investigation. It needed an explicit disposition for a few unresolved source tasks.

Each unfinished item should lead to one of four actions: retry after a known delay, split into a smaller task, assign a reviewer, or report a genuine external blocker. An empty runnable queue is not completion when deferred or review work remains.

Technical failure and research disposition must also stay separate. A timeout does not refute a hypothesis. A parser failure does not establish that an email contains no event. A debugger can repair execution; an investigator or reviewer must decide whether an explanation is unsupported, exhausted, or worth extending.

## What to retain for each future entry

For every incident, record the symptom, responsible layer, root cause, measured impact, recovery, and regression test. Preserve unsuccessful attempts and uncertainty rather than rewriting the history as if the first version worked. Where a proposed improvement has not been tested, say so.

The Stages 3–7 pilot should reuse these incidents as failure-injection scenarios: missing context, malformed replies, line-ending changes, stale cached failures, unavailable credentials, a queue with unfinished work but no active owner, and loss of the agreed objective across a long handoff. Centralized callbacks, automatic diagnostics, monitoring, and the Mac Codex relay are planned capabilities, not completed features at this checkpoint.

## Evidence and scope

The examples above come from retained source inspections, API receipts, task histories, and the experiment journal. The original research artifacts remain private. A [companion summary](data/experiment-summary.json) records the aggregate figures used in this article; it is an extracted summary, not an independent audit.

At the final foundation checkpoint, all **109,886 selected email outcomes** were resolved, with **102,833 active observations**. The ledger recorded **$21.83332310 confirmed** and **$1.51670004 unresolved reservations**. These are processing and source-linkage results, not proof that every model interpretation is correct. Historical charges remain separate evaluation material, not investigation-agent inputs. These retrospective lessons are kept separate from the evidence supplied to investigating agents.