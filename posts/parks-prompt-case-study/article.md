# How likely is the next word when Qwen reads the same passage twice?

The rabbit hole started with a sanity check: with model weights held fixed, does rescoring the same token IDs reproduce the probabilities recorded during generation?

We used one prompt as a test fixture: “Explain why cities need parks. Discuss trees, health, and public space.” We repeated and trimmed its token IDs to make inputs of different lengths, then varied the engine, batch size, and seed. That produced 90 responses from one prompt family. Across 3,012 sampled tokens, about 6% had rescoring-to-generation probability ratios outside 0.8–1.2. Most differences were small. A few were startling.

The observation that pulled us in: we replayed one difficult case in Transformers itself. With cached decoding, it gave the next token “ are” (ID 513, including the leading space) an 86.2% chance when the request ran alone and about 0.0006% when it ran in a batch of four. The weights and preceding tokens were fixed. When Transformers scored the whole sequence in parallel, it gave that token about 78% in either batch. That raised a more basic question: why could one engine disagree this much with itself?

Each check gave us a reason to do one more.

**Could the neighboring text explain it?** In the Transformers test, we put four identical copies of the prefix in one batch. Compared with processing one copy alone, the probability of “ are” fell from **86.22174% alone** to **0.000570%–0.000709%** across the four rows and three repeats. In the first repeat, the four probabilities were 0.000570%, 0.000570%, 0.000570%, and 0.000669%. Then we kept the request in the same batch position and changed its companions. In that control, the largest shift was 0.219 nats. The large drop survived even when every neighboring word was identical. [Recorded singleton and duplicate-row scores](parks-data/hf-row-layout.json)

**Which requests did the GPU actually process together?** In one vLLM trial we submitted three copies of the same 263-token prefix. The scheduler processed **request 5 alone** and **requests 6 and 7 together**. All three emitted “ trees” (token 12052, including the leading space). Request 5 assigned “ trees” a **17.42146%** probability. Requests 6 and 7 each assigned it **55.42365%**. Calling this a “batch of three” would hide the difference we were trying to explain. [Recorded requests and emitted token probabilities, trial 1](parks-data/focal-results.json)

**Could the API be reporting the wrong probability?** For a different candidate, “ health” (token 2730, including the leading space), we saved the raw model scores and did the arithmetic ourselves. In the solo run its raw score was 7.15625. Subtracting the vocabulary-wide normalization term, 17.684967, gave a log probability of −10.528717, or a probability of 0.00268%. The reconstructed log probability matched the API value exactly at the recorded precision. For that observation, we could follow the tiny probability all the way back to the model output. [Raw scores and reconstruction, trial 0](parks-data/focal-results.json)

**Did forcing a replay create the anomaly?** We let vLLM sample normally on the same prefix and inspected the odds it assigned to token 2730, regardless of which token it drew. Alone, the candidate got 0.00268%; beside an identical copy, it got 26.18%, nearly 9,800 times as high. We then compared ordinary sampling with forced replay at matching positions and execution widths. The score for “ health” agreed in [all 16 matched single-token comparisons](parks-data/16-candidate-token-comparisons.txt). In a separate check of all 248,320 vocabulary scores, [12 pairs could be matched](parks-data/12-full-distribution-comparisons.txt), and all 12 had zero measured KL divergence. Four rows in each arm had no counterpart. That gave us a reason to look inside the model. [Paired comparisons and full distributions](parks-data/focal-results.json)

We traced the first visible difference to a component in Qwen’s first layer that carries state across tokens. We never established exactly why its output changed.

The case study used about 6.4 H100-hours in total. The late layer-swapping tests alone took 36 GPU-minutes and nearly two hours of elapsed time. They advanced the mechanism question, without establishing exactly why the output changed.

## What the 90 responses actually represent

The starting text was “Explain why cities need parks. Discuss trees, health, and public space.” We repeated its token IDs and cut them to three lengths. Each engine ran the same 12 configurations. We used prompt/maximum-response lengths of 64/8, 256/30 and 512/64 tokens, batch sizes of one and four, and seeds 11 and 22. That produced 30 responses per engine, 90 in all. Early endings and different sampled continuations gave us 3,012 scored tokens. The responses are repeated measurements from one prompt family. They give us no estimate of differences across subject matter. [All 90 responses and paired token scores](parks-data/responses.jsonl) · [36 generation/replay file pairs with checksums](parks-data/case-index.json)

| Generator | Responses | Sampled tokens | Mean absolute log-probability gap, nats | Rescoring/generation ratio outside 0.8–1.2 |
|---|---:|---:|---:|---:|
| Transformers with cache | 30 | 972 | 0.0678 | 58 / 972 |
| SGLang | 30 | 1,020 | 0.0749 | 66 / 1,020 |
| vLLM | 30 | 1,020 | 0.0511 | 56 / 1,020 |

We rescored the recorded token IDs using parallel Transformers scoring. For each token, the ratio is its rescored probability divided by the probability recorded during generation. Across the archive, 180 of 3,012 token ratios fell outside that interval, about 6%. This is a count of tokens beyond a threshold. **It does not mean that token probabilities changed by 6%.** Different engines sampled different continuations. The table alone cannot rank their reliability on a common set of outputs. [Paired observations](parks-data/responses.jsonl)

## How often did a large gap affect a response?

| Generator | Tokens | Median absolute gap | P95 | P99 | Max | Ratio <0.8 | Ratio >1.2 | Responses affected |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hf | 972 | 0.0070 | 0.2371 | 0.9122 | 5.3676 | 33 | 25 | 20/30 |
| sglang | 1020 | 0.0076 | 0.2364 | 0.9410 | 11.1016 | 41 | 25 | 21/30 |
| vllm | 1020 | 0.0057 | 0.2289 | 0.5624 | 2.8058 | 36 | 20 | 25/30 |
| Pooled | 3012 | 0.0068 | 0.2351 | 0.8714 | 11.1016 | 110 | 70 | 66/90 |

A response counts as affected if even one token crossed the threshold. Although 180/3,012 tokens (5.98%) crossed the threshold, 66/90 responses (73.3%) contained at least one such token. Transformers assigned less than 0.8 times the generator probability on 110 tokens and more than 1.2 times on 70. P95 and P99 are percentiles of individual absolute log-probability gaps in nats, pooled over tokens. [Exact token scores](parks-data/responses.jsonl)

The archive also lets us split the counts by prompt length. Each cell gives out-of-range tokens divided by sampled tokens. The response cap grew with the prompt, so this comparison combines two changes. [Configurations and seeds](parks-data/case-index.json)

| Prompt tokens / response cap | hf | sglang | vllm |
| --- | --- | --- | --- |
| 64 / 8 | 0/80 | 1/80 | 7/80 |
| 256 / 30 | 23/300 | 33/300 | 35/300 |
| 512 / 64 | 35/592 | 32/640 | 14/640 |

## How we followed the discrepancy

| Controller turns | Question and observation |
|---|---|
| 14–22 | We chose difficult archived cases, fixed their token IDs, and replayed them. In a fresh replay of SGLang case 009 the median absolute gap across 120 tokens was 0.00486 nats, the largest was 11.66, and 10 ratios fell outside the interval. On the selected Transformers token 513, cached decoding gave 86.2% alone and about 0.0006% in batch four. Parallel teacher forcing gave 78.0% in either batch. Three warm trials reproduced the cached discrepancy. |
| 24–33 | We traced layers, changed row order and companions, swapped intermediate outputs and cache components, and examined attention and matrix-multiplication dispatch. With four identical rows, the selected cached score still fell 11.71–11.93 nats relative to the singleton. Changing the companions while keeping the focal slot fixed moved it by at most 0.219 nats in that control. Identical text ruled out different words in the neighboring requests as a necessary explanation. |
| 34–48 | In SGLang we varied request width, where prefill ended and one-token decoding began, and how the recurrent state was produced. We followed the same consumed token IDs through the scheduler, layer inputs, gate inputs and incoming state. Two tested paths differed by 2.2209 nats at token 513 even after we checked the causal coordinates. Changing the prefill or substituting state sometimes moved the score, and the size depended on the continuation. |
| 49–72 | In a vLLM forced replay, copies of the same sequence gave token 63074 odds of about 0.033% and 94.5% within a submitted batch. We tested eager execution, attention backends, layouts, exact-ID sampling, raw sampler inputs, intermediate layers and state substitutions. For the captured probe the queried score could be reconstructed within about 0.0000012 nats. This placed the discrepancy upstream of score reporting. Submission order, executed width and state slots could vary together. |
| 73–84 | We captured SGLang distributions during prefill and decode, then sampled a stress set and replayed its 616 token coordinates. A large gap at token 2730 led us to a 263-token prefix. On this prefix the largest observed singleton-to-batch shift was 9.19 nats with FlashInfer GDN prefill and 2.57 with Triton. The backend affected the size of the discrepancy. |
| 85–94 | We compared layer outputs across widths and found the first **measured** difference at the first block’s gated delta network (GDN), which carries state across tokens. Its recorded inputs matched. The block-zero comparison registered a BF16 output difference of 0.001953125. We replaced outputs in the first two blocks with singleton values. Four matched width-two pairs moved by −2.157 nats, with a residual −1.096 nats relative to singleton. Downstream differences recurred. Some rows lacked matched execution geometry and were excluded from that contrast. |
| 95–99 | We returned to the practical question. Would the effect survive ordinary sampling? We compared ordinary draws with forced replay, captured full vocabulary vectors, and had frozen Transformers score the tokens vLLM actually emitted. This separated a change in candidate odds from a change in the particular token drawn. |

Turn numbers identify controller records. Across this investigation the runtime ledger records **79 H100 leases** totaling about **6.40 GPU-hours**. Of these, 72 have exit code zero, four have exit code one, and three lack a recorded return code. A subsequent proposed run was rejected because its random seed depended on request index in one engine and original corpus row in the other. It contributed no measurement. The appendix lists the available artifacts for every lease, including incomplete ones. [Job and artifact inventory](parks-data/job-index.json)

## What changed across the vocabulary?

For the 263-token prefix we could compare all 248,320 next-token scores. In vLLM’s ordinary-sampling arm, going from an executed width of one to two moved token 2730 from 0.00268% to 26.18%. At width three it was about 0.057%. Increasing the batch size did not produce a monotonic effect. In turn 96, the ordinary and forced paths gave token 2730 the same score in all 16 matched pairs. Turn 98 compared the entire vocabulary. Matching by trial, executed width and row yielded 12 pairs, with zero measured KL divergence in both directions for every pair. Four ordinary rows and four forced rows had no match. [Full-distribution comparison and provenance](parks-data/focal-results.json)

We also took the 16 tokens actually sampled by vLLM under those conditions and asked frozen Transformers to score them in their original caller batches. The mean absolute gap was **1.727 nats**, the median **0.537**, and the maximum **8.525**. The mean full-vocabulary KL divergence from vLLM to Transformers was **1.923 nats**, with a maximum of **3.801**. Of the sampled-token ratios, **13/16** were outside the 0.8–1.2 interval. Broken out by vLLM’s *executed* width, that was 5/5 at width one, 8/8 at width two and 0/3 at width three. These were repeated draws at a prefix selected for disagreement. The 13/16 figure and the archive-wide 180/3,012 figure answer different questions. [Individual draws, aggregate statistics and width breakdown](parks-data/focal-results.json)

The full vectors show how much probability moved among *all* possible next tokens. A KL of zero means the distributions agree. The two directions can have different values because each gives more weight to tokens its starting distribution considers likely. The first two KL columns compare vLLM against itself at different widths. The third compares ordinary vLLM sampling with Transformers rescoring of the emitted rows. All three are in nats. [Focal vectors’ validation summaries](parks-data/focal-results.json)

| Executed width | Rows | P(token 2730) | KL solo → width | KL width → solo | Mean KL vLLM → Transformers | Emitted ratios outside |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5 | 0.00268% | 0.000 | 0.000 | 3.624 | 5/5 |
| 2 | 8 | 26.18028% | 2.731 | 2.968 | 1.575 | 8/8 |
| 3 | 3 | 0.05703% | 3.995 | 1.589 | 0.014 | 0/3 |

The smallest rescoring/generation ratio on an emitted token was **0.000198**, and the largest was **5.441**. At the low extreme Transformers assigned roughly one five-thousandth of the probability vLLM assigned to the same draw. On these 16 observations the median ratio was **1.710**. [Individual probabilities for all 16 draws](PARKS_NUMERICAL_APPENDIX.md)

## What we can explain, and where the explanation ends

A caller can submit four requests, and the engine can process one first and three together. A row is one request in the group actually processed. Recording the scheduler’s groupings explained why comparisons based only on the caller’s batch size could mislead us. Saving logits explained how the API arrived at its reported probabilities. Probing the GDN showed where a difference first became visible. Swapping intermediate outputs showed that some of the downstream change could be moved experimentally.

We still lack an isolated test that distinguishes arithmetic inside the first GDN operation from differences in its initial state or scheduling. The bounded follow-up is to save exact inputs, weights and starting state, run the operation alone and on two independent identical rows, and compare both with a higher-precision reference. The six late block-intervention jobs consumed 36 minutes of H100 lease time across 1 hour 54 minutes of elapsed time. They address the mechanism behind this selected example; they do not measure how often the discrepancy occurs across other prompts. [Lease inventory](parks-data/job-index.json)

On this selected prefix, the same frozen model assigned substantially different probabilities under different execution conditions. The captured outputs make those differences measurable, but do not yet isolate a single root cause. Because the responses came from one repeated prompt family and the follow-up prefix was selected for disagreement, these results do not establish how common the effect is across ordinary prompts.

## Data behind the article

The numerical appendix lists every configuration, every archived response, each ordinary/forced pair, all 16 Transformers replays and every recorded H100 lease. The accompanying JSONL preserves the individual token scores. [Full numerical appendix](PARKS_NUMERICAL_APPENDIX.md) · [All token measurements](parks-data/responses.jsonl)
