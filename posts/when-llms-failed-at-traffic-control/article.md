# I tried teaching language models to coordinate traffic. The simple baselines won.

The appealing version of this project was easy to imagine: a small city, one language-model agent at each traffic light, and messages passing between neighbors. An intersection sees a queue building, warns the next intersection, and the two make room for the approaching traffic. Reinforcement learning turns those conversations into better coordination.

The result was less appealing. In our clearest early comparison, a small Qwen model trained with PPO or GRPO completed **13.4 trips per episode**. An untuned fixed-time controller completed **17.0**. The learned policies produced the same traffic outcomes as an always-HOLD diagnostic.

We tried more training, a larger Qwen checkpoint, structured messages without free text, a public whiteboard, mandatory status broadcasts, daily traffic patterns, and finally a literal two-way road. The experiments taught us a lot about evaluation. They did not establish that LLM communication improved traffic control.

This is a record of that negative result—and of several ways we initially made it too easy to mistake activity for progress.

## What the agents actually controlled

The first brief described nine intersections. The learning experiments reported here used **four intersections in a 2×2 SUMO network**. [SUMO](https://eclipse.dev/sumo/docs/index.html) provided the traffic simulation; the models selected signal requests rather than driving the cars.

Four logical agents shared one Qwen model and one trainable LoRA adapter. They had different local observations: incoming vehicle counts, queues, waiting information, their current signal phase, and recent history. Shared weights did not mean shared access to the city.

In the original learning setup, an episode targeted 60 simulated seconds in 60 wall-clock seconds, with 0.2-second physics steps. Each agent decided every five seconds: twelve rounds, or 48 scheduled agent decisions per episode. The signal action was deliberately small:

- **HOLD:** keep the current permitted signal service.
- **SWITCH:** request the other direction, subject to minimum times and clearance phases.

The safety controller enforced legal transitions. An agent could not generate an arbitrary SUMO command or turn conflicting movements green.

Communication initially meant one private neighbor message per round. Structured fields identified the request, direction and severity; the hybrid version also generated up to 30 tokens of English. A message arrived in the next decision round. It could advise another agent, but could not change that agent's signal directly.

Later experiments changed the model, communication protocol and execution timing. Some ran offline, pausing simulated time during inference. Those runs should not be described as passing the original real-time deadline.

## What we rewarded—and what we measured

For the four-intersection experiments, the shared five-second reward became:

```text
reward = completed trips − 0.001 × intersection crossing vehicle-seconds
```

A separate timer tracked each vehicle's approach to, and passage through, each intersection. It accumulated time while a car moved, slowed down, or stopped. At every 0.2-second step, ten active timers contributed two vehicle-seconds. Crossing another intersection created another measurement. Unfinished timers had already contributed their elapsed time when the episode ended.

This quantity is **not just waiting at a red light**. It includes moving along the measured approach. Nor is it average completed-trip travel time.

Completed trips remained the primary outcome. Lower accumulated crossing time could be misleading: keep cars from entering and fewer of them accumulate time inside the network. Later variants also accounted for waiting to enter. We therefore retained entry backlog, unfinished trips and completed trips alongside crossing time.

The coefficient was a design choice. In this reward, one completed trip offsets 1,000 crossing vehicle-seconds. We did not establish that this was the best trade-off.

## The first serious comparison: a timer beat both learned checkpoints

We replayed ten fixed traffic scenarios under the same demand schedules and signal-safety constraints. A scenario fixed planned departures, origins, destinations and routes. It did **not** fix signal-crossing times or arrival outcomes; those depended on the controller and simulation.

| Controller | Mean completed trips | Mean crossing vehicle-seconds |
|---|---:|---:|
| Fixed-time | 17.0 | 1,795.22 |
| Longest-queue-first | 14.7 | 1,821.40 |
| Always HOLD | 13.4 | 1,826.74 |
| Qwen3-0.6B, GRPO, 20 epochs | 13.4 | 1,826.74 |
| Qwen3-0.6B, PPO, 40 epochs | 13.4 | 1,826.74 |

The fixed-time comparator requested a switch after fifteen seconds of green, subject to the same scheduling and clearance constraints. It was not an optimized city signal plan. Longest-queue-first switched when the opposing stopped queue was strictly larger. Always-HOLD was a diagnostic, not a useful city-wide objective.

![Mean completed trips across the same ten scenarios; fixed time 17.0, longest queue 14.7, and both learned checkpoints and always-HOLD 13.4.](figures/early-comparison.svg)

The two trained checkpoints matched always-HOLD **in every scenario** on both reported traffic metrics. An earlier GRPO checkpoint audit also explicitly found HOLD on all 480 signal decisions, without inference-deadline misses. Flat evaluation curves were not proof that the simulator had predetermined the outcomes; unchanged effective control could explain them.

Fixed-time completed 3.6 more trips on average than either final checkpoint. That is a result about these checkpoints and scenarios, not a fair algorithm-wide ranking of PPO against GRPO: their training budgets and settings differed.

There is another qualification. We repeatedly inspected the first three scenarios while developing the system, then expanded to ten. They became **validation scenarios**, not a pristine final test set.

[Download the per-scenario results](data/early-comparison.csv).

## More epochs were not a remedy

A later structured-only run used the larger Qwen3.8-27B-FP8 checkpoint with LoRA. It completed fifty PPO epochs: 25 updates, each with four fresh training episodes and two passes over the collected experience. That is 100 training episodes—not fifty independent traffic days and not fifty optimizer steps.

We evaluated the same ten validation scenarios before training and after every two epochs.

| Checkpoint | Mean completed trips | Mean crossing vehicle-seconds |
|---|---:|---:|
| Initial policy, epoch 0 | 13.1 | 1,891.72 |
| Best by validation trips, epoch 16 | 14.1 | 1,839.34 |
| Final policy, epoch 50 | 11.9 | 1,901.44 |
| Historical fixed-time reference | 17.0 | 1,795.22 |

![Validation completed trips fluctuate across fifty PPO epochs, staying below the fixed-time reference of seventeen trips.](figures/fifty-epochs.svg)

The adapter weights changed, the checkpoint reloaded, and the run completed. The final policy nevertheless performed worse than its own starting point. Even the best checkpoint selected using these validation results remained below fixed-time control.

This was one training run, not a multi-seed study. It does answer the narrower suggestion that simply training this configuration longer would necessarily solve the problem: it did not.

[Download the complete validation curve](data/fifty-epochs.csv).

## Messages could change a decision without improving traffic

Watching readable messages on a dashboard made cooperation look plausible. We needed to ask a more specific question: **did the recipient's choice depend on the message?**

In an epoch-ten hybrid evaluation, agents sent 477 messages. Of these, 416 were explicit requests to hold traffic or let traffic in; 377 reached a receiver before the episode ended. Twenty-four requests were followed by a matching change at the first response opportunity. Those matches represented only fifteen distinct signal changes, because several requests could match one switch.

That was association, not causation. The receiving agent might have switched because of its own queue anyway.

We then replayed frozen decision snapshots twice: once with the recorded inbox and once with that inbox removed, preserving local observations and retained history. Removing the inbox changed the preferred HOLD/SWITCH action in **39 of 207 hybrid snapshots**, and **36 of 204 structured-only snapshots**. Removing just the free-text fields changed 22 of the 207 hybrid preferred actions.

So the message input influenced the frozen policy. But this did not establish a throughput benefit. These were single-decision interventions, not complete counterfactual traffic episodes. Removing messages also changed prompt length and token positions. Earlier messages might already have shaped the local state we held fixed.

**Input sensitivity, following a request, and useful coordination are three different claims.** Our evidence supported the first more clearly than the last.

## The whiteboard experiment had a particularly revealing failure

We replaced private recipients with a shared whiteboard. All four agents could read delivered structured posts; traffic measurements and signal control remained local. The change also altered the prompt and posting action, so it was not a pure privacy-only ablation.

After ten epochs, mean completed trips fell from **13.8 before training to 12.7**. More revealing than the score was the communication audit: across all 480 epoch-ten validation decisions, the policy selected **NO_POST**. The same silence appeared at every evaluated checkpoint, including epoch zero.

Sampled training did contain posts. Deterministic validation selected each action factor's most likely option, which was not necessarily representative of the sampled training behavior. The board worked, but the evaluated policy was silent.

This meant we had not actually tested successful active whiteboard coordination. We had tested a policy that could post and usually chose not to during evaluation. We should have checked that distinction before interpreting the traffic score.

We subsequently made status broadcasting mandatory and separate from optional coordination. The simulator supplied truthful local status; the model selected an additional warning or traffic request. One untrained diagnostic produced 48 status posts, 40 hold requests, two congestion warnings and six let-traffic-in requests. It completed ten trips on one familiar scenario. That demonstrated communication delivery, not learned cooperation or improvement.

## Two environment redesigns exposed two different problems

The one-minute episodes were a short horizon for delayed traffic consequences. To study something more realistic, we built a full-day variant with morning and evening peaks and seeded traffic bursts. Half-hour policy decisions selected repeating green-duration programs; the simulation still advanced through every physical step.

At light demand, daily completed trips were close to the maximum scheduled demand. With 500-metre junction spacing and twice the original arrival intensity, fixed timing completed **132,811 of 132,890 scheduled trips across ten days: 99.94%**. Longer roads and more traffic had not yet produced a useful daily-throughput gap. A controller might still reduce delay, but had little room to improve completed trips if the backlog cleared later.

At five times the original intensity, there was a substantial backlog. On the same first three validation days, fixed timing averaged 20,287.3 completed trips, initial Qwen 13,348.0, and Qwen after two PPO epochs 6,471.7. Only two of the planned ten epochs fit into the five-hour allocation. That training experiment was incomplete and deteriorating, not a successful harder benchmark.

Profiling a frozen policy explained much of the runtime. One physical day required **432,000 simulation steps** and took about **49.9 minutes**, excluding model loading. SUMO step calls accounted for 30.6 minutes. The four-agent inference batches had a median warm latency of about 1.29 seconds, but the first call took 133.78 seconds. In this probe, simulation and per-step tracking dominated; making warm inference faster would not remove most of the runtime.

Then we simplified radically: two signals, a literal two-way road, fifty metres between signals, thirty scheduled cars, and sixty-second episodes. Crucially, there were **no conflicting cross-street movements**. Both directions could safely stay green. A red interval was an imposed delay rather than a necessary allocation between competing flows.

| Two-signal corridor controller | Mean completed trips | Mean crossing vehicle-seconds |
|---|---:|---:|
| Original fixed-time | 17.6 | 344.84 |
| Always green | 22.4 | 196.84 |
| Local adaptive | 21.8 | 224.24 |
| Qwen after 10 PPO epochs | 21.6 | 197.44 |

These means cover the same five demand seeds. Qwen improved over the original fixed-time comparator, but did not beat always green. Development-tuned fixed timings also matched always green by keeping the first green long enough to cover the episode. The trained Qwen row was carried forward from its saved evaluation, not remeasured in the later CPU baseline batch.

The simpler environment was useful for debugging. It was a weak test of coordination: removing the conflict also removed much of the reason to negotiate.

## The failures worth carrying forward

Some failures belonged to our implementation. An early text-generating run produced increasingly unreadable messages. Its objective included exploration pressure over generated words without anchoring them to the pretrained language distribution. Separating structured-action exploration from text generation and adding a language reference penalty improved readability in a short pilot; it did not establish factual grounding or better traffic control. Interrupted workers and stale progress metadata were operational failures too. They were not explanations to attach to every disappointing policy.

Other failures belonged to the experiment design. We changed environments and protocols too often to treat the whole sequence as a controlled study. We had short horizons, shared delayed rewards, repeatedly consulted validation cases, and baselines that sometimes revealed almost no room for improvement. A larger model or more epochs did not settle those questions.

Before spending on another training run, I would now want four things:

1. **A genuine control trade-off.** Competing movements, downstream capacity or another constraint that makes a local decision consequential.
2. **A measured gap between simple controls and a stronger reference.** Difficulty alone is not evidence of a learnable coordination opportunity.
3. **A communication intervention with closed-loop outcomes.** Run complete matched episodes with and without the channel, rather than infer benefit from plausible dialogue.
4. **A locked evaluation protocol.** Separate development scenarios from the final test; report trips, backlog and time with their denominators.

The conclusion is narrower than “LLMs cannot do traffic control.” We did not establish an advantage for the LLM-based coordination we built. The useful outcome was learning to demand behavioral and traffic evidence before calling a training run successful.

## Data and scope

This post synthesizes saved experiments recorded in November and December 2026. It reports archived results; no new training was run to write it. The model sizes, rewards, horizons and communication protocols changed between experiment families, so their scores are not interchangeable. The short-grid results, daily results and corridor results are separate comparisons.

Published companion files include the [ten-scenario comparison](data/early-comparison.csv), [fifty-epoch validation curve](data/fifty-epochs.csv), [selected later results](data/later-results.json), and [source manifest](data/sources.json). The manifest records source-document hashes and scope notes. It is not a release of all training logs, checkpoints or a turnkey reproduction package. None of these small, exploratory runs establishes a general limit on LLMs or reinforcement learning.
