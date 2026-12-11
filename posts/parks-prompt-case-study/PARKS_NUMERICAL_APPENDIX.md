# Parks case study in numbers

All log scores and KL divergences use natural logarithms. Tables round for display. Token and response counts use the recorded output lengths. The exact scores in the attached files retain their original precision.

## All 36 configurations

| Engine / case | Batch | Prompt / cap | Seed | Tokens | Mean absolute gap | P95 | Max | Outside |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hf/000 | 1 | 64 / 8 | 11 | 8 | 0.02751 | 0.06532 | 0.07603 | 0 |
| hf/001 | 1 | 64 / 8 | 22 | 8 | 0.04583 | 0.16122 | 0.21271 | 0 |
| hf/002 | 1 | 256 / 30 | 11 | 30 | 0.07453 | 0.22529 | 1.12763 | 2 |
| hf/003 | 1 | 256 / 30 | 22 | 30 | 0.06302 | 0.24094 | 1.12763 | 2 |
| hf/004 | 1 | 512 / 64 | 11 | 64 | 0.06781 | 0.23741 | 1.52234 | 5 |
| hf/005 | 1 | 512 / 64 | 22 | 64 | 0.04224 | 0.13365 | 1.52234 | 1 |
| hf/006 | 4 | 64 / 8 | 11 | 32 | 0.02922 | 0.09473 | 0.15527 | 0 |
| hf/007 | 4 | 64 / 8 | 22 | 32 | 0.02015 | 0.08402 | 0.09473 | 0 |
| hf/008 | 4 | 256 / 30 | 11 | 120 | 0.06898 | 0.23767 | 1.75218 | 10 |
| hf/009 | 4 | 256 / 30 | 22 | 120 | 0.06292 | 0.23714 | 0.62783 | 9 |
| hf/010 | 4 | 512 / 64 | 11 | 256 | 0.05758 | 0.23782 | 2.79079 | 18 |
| hf/011 | 4 | 512 / 64 | 22 | 208 | 0.10563 | 0.21235 | 5.36762 | 11 |
| sglang/000 | 1 | 64 / 8 | 11 | 8 | 0.03630 | 0.14645 | 0.18248 | 0 |
| sglang/001 | 1 | 64 / 8 | 22 | 8 | 0.03459 | 0.14288 | 0.19252 | 1 |
| sglang/002 | 1 | 256 / 30 | 11 | 30 | 0.14631 | 0.26572 | 2.50054 | 3 |
| sglang/003 | 1 | 256 / 30 | 22 | 30 | 0.07956 | 0.14419 | 1.57099 | 1 |
| sglang/004 | 1 | 512 / 64 | 11 | 64 | 0.05569 | 0.17414 | 1.23029 | 2 |
| sglang/005 | 1 | 512 / 64 | 22 | 64 | 0.04656 | 0.17575 | 1.23029 | 4 |
| sglang/006 | 4 | 64 / 8 | 11 | 32 | 0.03622 | 0.11654 | 0.13500 | 0 |
| sglang/007 | 4 | 64 / 8 | 22 | 32 | 0.03503 | 0.11657 | 0.14472 | 0 |
| sglang/008 | 4 | 256 / 30 | 11 | 120 | 0.09977 | 0.36700 | 2.68396 | 13 |
| sglang/009 | 4 | 256 / 30 | 22 | 120 | 0.21107 | 0.54380 | 11.10161 | 16 |
| sglang/010 | 4 | 512 / 64 | 11 | 256 | 0.04151 | 0.18628 | 0.73061 | 13 |
| sglang/011 | 4 | 512 / 64 | 22 | 256 | 0.04823 | 0.18541 | 0.73061 | 13 |
| vllm/000 | 1 | 64 / 8 | 11 | 8 | 0.07823 | 0.31147 | 0.44543 | 1 |
| vllm/001 | 1 | 64 / 8 | 22 | 8 | 0.02359 | 0.06772 | 0.07020 | 0 |
| vllm/002 | 1 | 256 / 30 | 11 | 30 | 0.05168 | 0.18027 | 0.32246 | 2 |
| vllm/003 | 1 | 256 / 30 | 22 | 30 | 0.11813 | 0.24718 | 2.74281 | 2 |
| vllm/004 | 1 | 512 / 64 | 11 | 64 | 0.02820 | 0.09785 | 0.26519 | 2 |
| vllm/005 | 1 | 512 / 64 | 22 | 64 | 0.01705 | 0.07064 | 0.19227 | 1 |
| vllm/006 | 4 | 64 / 8 | 11 | 32 | 0.06615 | 0.28344 | 0.42036 | 5 |
| vllm/007 | 4 | 64 / 8 | 22 | 32 | 0.03049 | 0.10141 | 0.22890 | 1 |
| vllm/008 | 4 | 256 / 30 | 11 | 120 | 0.09205 | 0.36947 | 1.94703 | 19 |
| vllm/009 | 4 | 256 / 30 | 22 | 120 | 0.08301 | 0.33604 | 2.80579 | 12 |
| vllm/010 | 4 | 512 / 64 | 11 | 256 | 0.03879 | 0.15982 | 1.44234 | 5 |
| vllm/011 | 4 | 512 / 64 | 22 | 256 | 0.03628 | 0.13581 | 0.90782 | 6 |

[Case files, checksums and unrounded statistics](parks-data/case-index.json)

## All 90 responses

| Engine / case | Row | Tokens | Outside | Mean absolute gap | Max absolute gap | Signed sequence gap |
| --- | --- | --- | --- | --- | --- | --- |
| hf/case-000.json | 0 | 8 | 0 | 0.02751 | 0.07603 | +0.06803 |
| hf/case-001.json | 0 | 8 | 0 | 0.04583 | 0.21271 | -0.18997 |
| hf/case-002.json | 0 | 30 | 2 | 0.07453 | 1.12763 | -1.18574 |
| hf/case-003.json | 0 | 30 | 2 | 0.06302 | 1.12763 | -1.51975 |
| hf/case-004.json | 0 | 64 | 5 | 0.06781 | 1.52234 | -2.94369 |
| hf/case-005.json | 0 | 64 | 1 | 0.04224 | 1.52234 | -1.07301 |
| hf/case-006.json | 0 | 8 | 0 | 0.02376 | 0.06113 | +0.14583 |
| hf/case-006.json | 1 | 8 | 0 | 0.04025 | 0.15527 | +0.09296 |
| hf/case-006.json | 2 | 8 | 0 | 0.02378 | 0.09473 | -0.15077 |
| hf/case-006.json | 3 | 8 | 0 | 0.02910 | 0.09473 | -0.22896 |
| hf/case-007.json | 0 | 8 | 0 | 0.02602 | 0.09473 | -0.20435 |
| hf/case-007.json | 1 | 8 | 0 | 0.01724 | 0.04975 | +0.05772 |
| hf/case-007.json | 2 | 8 | 0 | 0.02378 | 0.09473 | -0.15077 |
| hf/case-007.json | 3 | 8 | 0 | 0.01356 | 0.07525 | -0.04307 |
| hf/case-008.json | 0 | 30 | 3 | 0.08530 | 1.01286 | +1.56665 |
| hf/case-008.json | 1 | 30 | 2 | 0.03877 | 0.24782 | -0.08364 |
| hf/case-008.json | 2 | 30 | 3 | 0.10287 | 1.75218 | -2.60274 |
| hf/case-008.json | 3 | 30 | 2 | 0.04896 | 0.24782 | -0.47376 |
| hf/case-009.json | 0 | 30 | 2 | 0.06008 | 0.62775 | +0.24487 |
| hf/case-009.json | 1 | 30 | 2 | 0.06912 | 0.24782 | -0.46863 |
| hf/case-009.json | 2 | 30 | 3 | 0.06497 | 0.62783 | -0.40436 |
| hf/case-009.json | 3 | 30 | 2 | 0.05751 | 0.24782 | -0.14573 |
| hf/case-010.json | 0 | 64 | 4 | 0.05058 | 0.87102 | +0.29332 |
| hf/case-010.json | 1 | 64 | 2 | 0.06736 | 2.79079 | -3.32435 |
| hf/case-010.json | 2 | 64 | 6 | 0.05327 | 0.87102 | +0.62792 |
| hf/case-010.json | 3 | 64 | 6 | 0.05910 | 0.87102 | -0.62090 |
| hf/case-011.json | 0 | 64 | 3 | 0.12673 | 5.36762 | -5.93103 |
| hf/case-011.json | 1 | 64 | 3 | 0.04384 | 0.87102 | -0.27841 |
| hf/case-011.json | 2 | 64 | 4 | 0.13680 | 5.36762 | -5.64856 |
| hf/case-011.json | 3 | 16 | 1 | 0.14374 | 2.12898 | +2.01605 |
| sglang/case-000.json | 0 | 8 | 0 | 0.03630 | 0.18248 | -0.25727 |
| sglang/case-001.json | 0 | 8 | 1 | 0.03459 | 0.19252 | +0.24551 |
| sglang/case-002.json | 0 | 30 | 3 | 0.14631 | 2.50054 | +1.94481 |
| sglang/case-003.json | 0 | 30 | 1 | 0.07956 | 1.57099 | +1.55878 |
| sglang/case-004.json | 0 | 64 | 2 | 0.05569 | 1.23029 | +1.34667 |
| sglang/case-005.json | 0 | 64 | 4 | 0.04656 | 1.23029 | +0.70779 |
| sglang/case-006.json | 0 | 8 | 0 | 0.01752 | 0.07315 | -0.04796 |
| sglang/case-006.json | 1 | 8 | 0 | 0.05994 | 0.13248 | -0.29076 |
| sglang/case-006.json | 2 | 8 | 0 | 0.02561 | 0.07315 | +0.01372 |
| sglang/case-006.json | 3 | 8 | 0 | 0.04180 | 0.13500 | +0.15641 |
| sglang/case-007.json | 0 | 8 | 0 | 0.04538 | 0.14472 | +0.07383 |
| sglang/case-007.json | 1 | 8 | 0 | 0.04604 | 0.11405 | -0.07873 |
| sglang/case-007.json | 2 | 8 | 0 | 0.03075 | 0.09829 | +0.04280 |
| sglang/case-007.json | 3 | 8 | 0 | 0.01795 | 0.07315 | -0.04453 |
| sglang/case-008.json | 0 | 30 | 3 | 0.07736 | 0.87146 | -1.63137 |
| sglang/case-008.json | 1 | 30 | 3 | 0.12100 | 2.68396 | -3.46040 |
| sglang/case-008.json | 2 | 30 | 3 | 0.06074 | 0.36700 | -0.09765 |
| sglang/case-008.json | 3 | 30 | 4 | 0.13997 | 2.68396 | -3.44653 |
| sglang/case-009.json | 0 | 30 | 2 | 0.13612 | 3.00800 | +3.61883 |
| sglang/case-009.json | 1 | 30 | 4 | 0.13609 | 2.68396 | -3.90109 |
| sglang/case-009.json | 2 | 30 | 4 | 0.09839 | 0.94104 | +0.13266 |
| sglang/case-009.json | 3 | 30 | 6 | 0.47370 | 11.10161 | -11.75602 |
| sglang/case-010.json | 0 | 64 | 6 | 0.05459 | 0.66811 | -2.49313 |
| sglang/case-010.json | 1 | 64 | 3 | 0.03751 | 0.31344 | +0.13950 |
| sglang/case-010.json | 2 | 64 | 2 | 0.03164 | 0.36706 | -0.62235 |
| sglang/case-010.json | 3 | 64 | 2 | 0.04228 | 0.73061 | -1.27200 |
| sglang/case-011.json | 0 | 64 | 4 | 0.05392 | 0.73061 | -1.67634 |
| sglang/case-011.json | 1 | 64 | 3 | 0.04014 | 0.38294 | +1.12441 |
| sglang/case-011.json | 2 | 64 | 4 | 0.05244 | 0.41811 | -0.97922 |
| sglang/case-011.json | 3 | 64 | 2 | 0.04642 | 0.51939 | +1.00728 |
| vllm/case-000.json | 0 | 8 | 1 | 0.07823 | 0.44543 | +0.40916 |
| vllm/case-001.json | 0 | 8 | 0 | 0.02359 | 0.07020 | -0.18483 |
| vllm/case-002.json | 0 | 30 | 2 | 0.05168 | 0.32246 | -0.14054 |
| vllm/case-003.json | 0 | 30 | 2 | 0.11813 | 2.74281 | -3.48489 |
| vllm/case-004.json | 0 | 64 | 2 | 0.02820 | 0.26519 | -0.26711 |
| vllm/case-005.json | 0 | 64 | 1 | 0.01705 | 0.19227 | +0.19793 |
| vllm/case-006.json | 0 | 8 | 1 | 0.05919 | 0.22860 | +0.28077 |
| vllm/case-006.json | 1 | 8 | 2 | 0.09211 | 0.42036 | -0.72731 |
| vllm/case-006.json | 2 | 8 | 2 | 0.08997 | 0.29852 | +0.16008 |
| vllm/case-006.json | 3 | 8 | 0 | 0.02332 | 0.09930 | -0.17616 |
| vllm/case-007.json | 0 | 8 | 0 | 0.02371 | 0.12118 | +0.06294 |
| vllm/case-007.json | 1 | 8 | 0 | 0.01995 | 0.07756 | +0.09232 |
| vllm/case-007.json | 2 | 8 | 1 | 0.04390 | 0.22890 | +0.25522 |
| vllm/case-007.json | 3 | 8 | 0 | 0.03439 | 0.08524 | -0.08465 |
| vllm/case-008.json | 0 | 30 | 2 | 0.05626 | 0.36639 | +0.00706 |
| vllm/case-008.json | 1 | 30 | 6 | 0.12296 | 0.80027 | -0.99981 |
| vllm/case-008.json | 2 | 30 | 4 | 0.09811 | 1.94703 | -2.54175 |
| vllm/case-008.json | 3 | 30 | 7 | 0.09088 | 0.42798 | +0.88720 |
| vllm/case-009.json | 0 | 30 | 3 | 0.11927 | 2.80579 | -3.40566 |
| vllm/case-009.json | 1 | 30 | 4 | 0.08928 | 1.33123 | +1.37697 |
| vllm/case-009.json | 2 | 30 | 3 | 0.08798 | 1.56003 | -2.26640 |
| vllm/case-009.json | 3 | 30 | 2 | 0.03552 | 0.34737 | -0.46895 |
| vllm/case-010.json | 0 | 64 | 1 | 0.04805 | 0.90782 | +1.05586 |
| vllm/case-010.json | 1 | 64 | 1 | 0.03101 | 0.23066 | -0.05240 |
| vllm/case-010.json | 2 | 64 | 2 | 0.04725 | 1.44234 | -1.47277 |
| vllm/case-010.json | 3 | 64 | 1 | 0.02883 | 0.34859 | -0.32320 |
| vllm/case-011.json | 0 | 64 | 2 | 0.04059 | 0.90782 | +0.72121 |
| vllm/case-011.json | 1 | 64 | 2 | 0.03664 | 0.56734 | -0.63720 |
| vllm/case-011.json | 2 | 64 | 1 | 0.03632 | 0.69234 | -0.54954 |
| vllm/case-011.json | 3 | 64 | 1 | 0.03158 | 0.25441 | +0.09089 |

The signed sequence gap sums rescored minus generation log probabilities over the observed tokens. [Exact IDs and both scores for all 3,012 tokens](parks-data/responses.jsonl)

## All 16 ordinary emissions replayed in Transformers

| Trial / request | Submitted / executed width | Emitted ID | vLLM probability | Rescored probability | Rescoring / vLLM | KL vLLM → Transformers |
| --- | --- | --- | --- | --- | --- | --- |
| 0 / 1 | 1 / 1 | 678 | 1.52227% | 0.00519% | 0.003410 | 3.50573 |
| 1 / 5 | 3 / 1 | 12052 | 17.42146% | 94.75079% | 5.438740 | 3.80065 |
| 1 / 6 | 3 / 2 | 12052 | 55.42365% | 94.75079% | 1.709573 | 1.42420 |
| 1 / 7 | 3 / 2 | 12052 | 55.42365% | 94.75079% | 1.709573 | 1.42420 |
| 2 / 8 | 4 / 1 | 678 | 1.52227% | 0.00519% | 0.003410 | 3.50573 |
| 2 / 9 | 4 / 3 | 12052 | 96.86487% | 94.78951% | 0.978575 | 0.01440 |
| 2 / 10 | 4 / 3 | 12052 | 96.86487% | 94.78951% | 0.978575 | 0.01440 |
| 2 / 11 | 4 / 3 | 12052 | 96.86487% | 94.78951% | 0.978575 | 0.01440 |
| 3 / 20 | 4 / 2 | 12052 | 55.42365% | 94.78951% | 1.710272 | 1.72548 |
| 3 / 21 | 4 / 2 | 12052 | 55.42365% | 94.78951% | 1.710272 | 1.72548 |
| 3 / 22 | 4 / 2 | 12052 | 55.42365% | 94.78951% | 1.710272 | 1.72548 |
| 3 / 23 | 4 / 2 | 12052 | 55.42365% | 94.78951% | 1.710272 | 1.72548 |
| 4 / 24 | 3 / 1 | 678 | 1.52227% | 0.00030% | 0.000198 | 3.80065 |
| 4 / 25 | 3 / 2 | 12052 | 55.42365% | 94.75079% | 1.709573 | 1.42420 |
| 4 / 26 | 3 / 2 | 12052 | 55.42365% | 94.75079% | 1.709573 | 1.42420 |
| 5 / 30 | 1 / 1 | 12052 | 17.42146% | 94.78951% | 5.440962 | 3.50573 |

## Ordinary and forced vLLM pairs

### Turn 96, candidate scores

Matched pairs: 16. Unmatched ordinary rows: 0. Unmatched forced rows: 0.

| trial | executed_width | row | sample_target_nats | trace_target_nats | sample_minus_trace_nats |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 |
| 1 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 |
| 1 | 2 | 0 | -1.3401638269424438 | -1.3401638269424438 | 0.0 |
| 1 | 2 | 1 | -1.3401638269424438 | -1.3401638269424438 | 0.0 |
| 2 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 |
| 2 | 3 | 0 | -7.469353199005127 | -7.469353199005127 | 0.0 |
| 2 | 3 | 1 | -7.469353199005127 | -7.469353199005127 | 0.0 |
| 2 | 3 | 2 | -7.469353199005127 | -7.469353199005127 | 0.0 |
| 3 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 |
| 3 | 3 | 0 | -7.469353199005127 | -7.469353199005127 | 0.0 |
| 3 | 3 | 1 | -7.469353199005127 | -7.469353199005127 | 0.0 |
| 3 | 3 | 2 | -7.469353199005127 | -7.469353199005127 | 0.0 |
| 4 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 |
| 4 | 2 | 0 | -1.3401638269424438 | -1.3401638269424438 | 0.0 |
| 4 | 2 | 1 | -1.3401638269424438 | -1.3401638269424438 | 0.0 |
| 5 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 |

### Turn 98, full vocabulary

Matched pairs: 12. Unmatched ordinary rows: 4. Unmatched forced rows: 4.

| trial | executed_width | row | sample_target_nats | trace_target_nats | sample_minus_trace_nats | kl_sample_to_trace_nats | kl_trace_to_sample_nats |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 | 0.0 | 0.0 |
| 1 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 | 0.0 | 0.0 |
| 1 | 2 | 0 | -1.3401638269424438 | -1.3401638269424438 | 0.0 | 0.0 | 0.0 |
| 1 | 2 | 1 | -1.3401638269424438 | -1.3401638269424438 | 0.0 | 0.0 | 0.0 |
| 2 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 | 0.0 | 0.0 |
| 2 | 3 | 0 | -7.469353199005127 | -7.469353199005127 | 0.0 | 0.0 | 0.0 |
| 2 | 3 | 1 | -7.469353199005127 | -7.469353199005127 | 0.0 | 0.0 | 0.0 |
| 2 | 3 | 2 | -7.469353199005127 | -7.469353199005127 | 0.0 | 0.0 | 0.0 |
| 4 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 | 0.0 | 0.0 |
| 4 | 2 | 0 | -1.3401638269424438 | -1.3401638269424438 | 0.0 | 0.0 | 0.0 |
| 4 | 2 | 1 | -1.3401638269424438 | -1.3401638269424438 | 0.0 | 0.0 | 0.0 |
| 5 | 1 | 0 | -10.528717041015625 | -10.528717041015625 | 0.0 | 0.0 | 0.0 |

[Sampling and rescoring validation data](parks-data/focal-results.json)

## All 79 GPU leases

| Turn | Lease seconds | Recorded exit | Result artifact |
| --- | --- | --- | --- |
| 00014 | 43.564 | 1 | — |
| 00015 | 212.495 | 0 | hf-replay-pilot.json |
| 00016 | 206.082 | 0 | sglang-outlier-probe.json |
| 00017 | 189.275 | 0 | sglang-outlier-probe.json |
| 00018 | 215.491 | 0 | sglang-outlier-probe.json |
| 00020 | 237.979 | 1 | vllm-common-replay.json |
| 00021 | 347.882 | 0 | vllm-common-replay.json |
| 00022 | 361.589 | 0 | hf-shape-replay.json |
| 00024 | 213.125 | 0 | hf-layer-replay.json |
| 00025 | 199.204 | 0 | hf-mixer-swap.json |
| 00026 | 192.726 | 0 | hf-row-layout.json |
| 00028 | 187.981 | 0 | hf-crossed-cache.json |
| 00029 | 196.769 | 0 | hf-cache-families.json |
| 00031 | 197.638 | 0 | hf-stock-sampler.json |
| 00032 | 340.358 | 0 | hf-attention-dispatch.json |
| 00033 | 345.258 | 0 | hf-prefill-gemm.json |
| 00034 | 219.929 | 0 | sglang-request-width.json |
| 00035 | 217.97 | unrecorded | sglang-prefix-partition.json |
| 00036 | 256.72 | 0 | sglang-chunked-prefill.json |
| 00037 | 200.977 | 0 | sglang-eager-coordinates.json |
| 00038 | 208.567 | 0 | sglang-eager-layer-rows.json |
| 00039 | 210.668 | 0 | sglang-gdn-internals.json |
| 00040 | 209.576 | 0 | sglang-gdn-unfused-decode.json |
| 00041 | 225.383 | 0 | sglang-gdn-recurrence-input.json |
| 00042 | 216.311 | 0 | sglang-gdn-incoming-state.json |
| 00043 | 197.798 | 0 | sglang-gdn-gate-input.json |
| 00044 | 211.095 | 0 | sglang-gdn-triton-prefill.json |
| 00045 | 206.132 | 0 | sglang-gdn-triton-fixed-prefix.json |
| 00046 | 240.53 | 0 | sglang-gdn-triton-layer0-core-swap.json |
| 00047 | 215.235 | 0 | sglang-gdn-triton-fixed-state.json |
| 00048 | 236.147 | 0 | sglang-gdn-triton-fixed-state-swap.json |
| 00049 | 378.419 | 0 | vllm-shape-replay.json |
| 00050 | 345.458 | 0 | vllm-shape-replay-eager.json |
| 00051 | 65.872 | 1 | — |
| 00052 | 372.229 | 0 | vllm-shape-replay-eager-triton.json |
| 00053 | 370.856 | 0 | vllm-prefix-replay.json |
| 00054 | 369.765 | 0 | vllm-top-scores.json |
| 00055 | 350.872 | 0 | vllm-batch-layout.json |
| 00056 | 357.038 | 0 | vllm-exact-id-sampling.json |
| 00057 | 376.357 | 1 | — |
| 00058 | 363.121 | 0 | vllm-sampler-input.json |
| 00059 | 416.199 | 0 | vllm-layer-boundaries.json |
| 00060 | 352.78 | unrecorded | — |
| 00061 | 359.578 | 0 | vllm-block-one.json |
| 00062 | 387.239 | unrecorded | — |
| 00063 | 360.081 | 0 | vllm-block-zero.json |
| 00064 | 372.907 | 0 | vllm-gdn-positions.json |
| 00065 | 366.358 | 0 | vllm-gdn-vectors.json |
| 00066 | 382.668 | 0 | vllm-gdn-swap.json |
| 00067 | 407.551 | 0 | vllm-gdn-swap-block-one.json |
| 00068 | 381.29 | 0 | vllm-gdn-swap-block-one-positions.json |
| 00069 | 284.368 | 0 | vllm-gdn-replace-block-one.json |
| 00070 | 285.924 | 0 | vllm-gdn-downstream.json |
| 00071 | 364.555 | 0 | vllm-gdn-downstream-sublayers.json |
| 00072 | 250.176 | 0 | vllm-temperature.json |
| 00073 | 208.498 | 0 | sglang-focal-distribution.json |
| 00074 | 207.58 | 0 | sglang-focal-decode-distribution.json |
| 00075 | 202.303 | 0 | sglang-sampled-stress.json |
| 00076 | 253.013 | 0 | hf-sglang-stress-replay.json |
| 00077 | 408.702 | 0 | vllm-sglang-stress-replay.json |
| 00078 | 400.861 | 0 | vllm-sglang-stress-layout.json |
| 00081 | 322.948 | 0 | vllm-sglang-stress-sampler.json |
| 00082 | 359.043 | 0 | vllm-stress-duplicate-prefix.json |
| 00083 | 331.267 | 0 | vllm-stress-prefill-width.json |
| 00084 | 255.168 | 0 | vllm-stress-prefill-flashinfer.json |
| 00085 | 335.105 | 0 | vllm-stress-prefill-layers.json |
| 00086 | 364.476 | 0 | vllm-stress-prefill-block-zero.json |
| 00087 | 354.851 | 0 | vllm-stress-prefill-gdn-positions.json |
| 00088 | 360.945 | 0 | vllm-stress-prefill-gdn-replacement.json |
| 00089 | 331.046 | 0 | vllm-stress-prefill-next-block.json |
| 00091 | 393.71 | 0 | vllm-stress-prefill-two-blocks.json |
| 00092 | 359.792 | 0 | vllm-stress-prefill-downstream.json |
| 00093 | 350.297 | 0 | vllm-stress-prefill-block-two.json |
| 00094 | 365.57 | 0 | vllm-stress-prefill-block-two-triton.json |
| 00095 | 341.127 | 0 | vllm-stress-prefill-sample.json |
| 00096 | 360.553 | 0 | vllm-stress-prefill-paths.json |
| 00097 | 336.513 | 0 | vllm-stress-prefill-paths-triton.json |
| 00098 | 343.487 | 0 | vllm-stress-prefill-full.json |
| 00099 | 199.704 | 0 | hf-vllm-prefill.json |

[Full artifact paths](parks-data/job-index.json)
